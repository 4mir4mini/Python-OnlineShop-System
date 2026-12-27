import builtins
import copy
import io
import json as json
import os
import tempfile
from contextlib import contextmanager
from functools import wraps
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent
DEFAULTS = {'users.json': [], 'products.json': [], 'orders.json': [], 'purchases.json': []}


class DataError(Exception):
    pass


def validate(filename, data):
    def number(value, minimum=0):
        return type(value) is int and value >= minimum

    def require(condition):
        if not condition:
            raise DataError('Invalid data in ' + filename)

    if filename == 'admin.json':
        require(isinstance(data, dict) and all(isinstance(data.get(k), str) and data[k].strip() for k in ('username', 'password')))
    elif filename in DEFAULTS:
        require(isinstance(data, list))
        ids = set()
        names = set()
        for item in data:
            require(isinstance(item, dict))
            if filename in ('users.json', 'products.json'):
                require(number(item.get('id'), 1) and item['id'] not in ids)
                ids.add(item['id'])
            if filename == 'users.json':
                require(all(isinstance(item.get(k), str) and item[k].strip() for k in ('username', 'password')))
                require(item['username'] not in names)
                names.add(item['username'])
            elif filename == 'products.json':
                require(isinstance(item.get('name'), str) and bool(item['name'].strip()))
                require(number(item.get('price'), 1) and number(item.get('quantity')))
            else:
                require(isinstance(item.get('products'), list))
                require(isinstance(item.get('username'), str) or number(item.get('user_id'), 1))
                require(number(item.get('total', item.get('total_price'))))
                for product in item['products']:
                    require(isinstance(product, dict))
                    require(isinstance(product.get('name'), str))
                    require(number(product.get('price'), 1) and number(product.get('quantity'), 1))
    return data


def load_json(filename):
    try:
        with builtins.open(DATA_DIR / filename, encoding='utf-8-sig') as file:
            data = json.load(file)
    except FileNotFoundError:
        if filename not in DEFAULTS:
            raise
        data = copy.deepcopy(DEFAULTS[filename])
    return validate(filename, data)


def save_json(filename, data):
    validate(filename, data)
    descriptor, temporary = tempfile.mkstemp(prefix='.' + filename, suffix='.tmp', dir=DATA_DIR)
    try:
        with os.fdopen(descriptor, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
            file.flush()
            os.fsync(file.fileno())
        os.replace(temporary, DATA_DIR / filename)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


@contextmanager
def open(filename, mode):
    """Keep the original file/f variable names and with-open call sites."""
    if mode == 'r':
        with io.StringIO(json.dumps(load_json(filename))) as file:
            yield file
    elif mode == 'w':
        with io.StringIO() as file:
            yield file
            save_json(filename, json.loads(file.getvalue()))
    else:
        raise ValueError('Unsupported file mode')


def normalize_orders(orders):
    users = load_json('users.json')
    by_id = {user['id']: user['username'] for user in users}
    by_name = {user['username']: user['id'] for user in users}
    purchases = copy.deepcopy(orders)
    used = {order['id'] for order in purchases if type(order.get('id')) is int and order['id'] > 0}
    next_id = max(used, default=0) + 1
    seen = set()
    for order in purchases:
        if type(order.get('id')) is not int or order['id'] <= 0 or order['id'] in seen:
            order['id'] = next_id
            next_id += 1
        seen.add(order['id'])
        order.setdefault('username', by_id.get(order.get('user_id'), '[unknown user]'))
        order.setdefault('user_id', by_name.get(order['username']))
        order.setdefault('total', order.get('total_price'))
        order['total_price'] = order['total']
    return purchases


def load_orders():
    orders = normalize_orders(load_json('orders.json'))
    purchases = normalize_orders(load_json('purchases.json'))
    unmatched = list(orders)
    for kharid in purchases:
        match = next((order for order in unmatched if order == kharid), None)
        if match is None:
            orders.append(kharid)
        else:
            unmatched.remove(match)
    return normalize_orders(orders)


def recover_checkout():
    path = DATA_DIR / '.checkout-backup.json'
    if path.exists():
        with builtins.open(path, encoding='utf-8') as file:
            backup = json.load(file)
        if not isinstance(backup, dict) or set(backup) != {'products.json', 'orders.json', 'purchases.json'}:
            raise DataError('Invalid checkout backup')
        for filename, data in backup.items():
            validate(filename, data)
        for filename, data in backup.items():
            save_json(filename, data)
        path.unlink()


def commit_checkout(products, orders):
    recover_checkout()
    orders = normalize_orders(orders)
    changes = {'products.json': products, 'orders.json': orders, 'purchases.json': orders}
    for filename, data in changes.items():
        validate(filename, data)
    backup = {filename: load_json(filename) for filename in changes}
    save_json('.checkout-backup.json', backup)
    try:
        for filename, data in changes.items():
            save_json(filename, data)
        (DATA_DIR / '.checkout-backup.json').unlink()
    except OSError:
        try:
            recover_checkout()
        except OSError:
            raise SystemExit('Checkout recovery required. Fix file access and restart.')
        raise


def handle_errors(function):
    @wraps(function)
    def wrapped(*args, **kwargs):
        try:
            return function(*args, **kwargs)
        except json.JSONDecodeError:
            print('Invalid JSON File !')
        except DataError:
            print('Invalid JSON Data !')
        except ValueError:
            print('Please Enter A Valid Number !')
        except OSError:
            print('File Access Error !')
    return wrapped
