import unittest

from utils import utils


class TestUtils(unittest.TestCase):

    def setUp(self):
        self.correct_url = "https://www.jsonkeeper.com/b/VK9M"
        self.wrong_url = "https://www.jsonkeeper.com/b/VK11M"
        self.data_to_test = [
            {
                "id": 441945886,
                "state": "EXECUTED",
                "date": "2024-08-26T10:50:58.294041",
                "operationAmount": {
                    "amount": "31957.58",
                    "currency": {
                        "name": "руб.",
                        "code": "RUB"
                    }
                },
                "description": "Перевод организации",
                "from": "Maestro 1596837868705199",
                "to": "Счет 64686473678894779589"
            },
            {
                "id": 41428829,
                "state": "EXECUTED",
                "date": "2019-07-03T18:35:29.512364",
                "operationAmount": {
                    "amount": "8221.37",
                    "currency": {
                        "name": "USD",
                        "code": "USD"
                    }
                },
                "description": "Перевод организации",
                "from": "MasterCard 7158300734726758",
                "to": "Счет 35383033474447895560"
            },
            {
                "id": 939719570,
                "state": "EXECUTED",
                "date": "2018-06-30T02:08:58.425572",
                "operationAmount": {
                    "amount": "9824.07",
                    "currency": {
                        "name": "USD",
                        "code": "USD"
                    }
                },
                "description": "Перевод организации",
                "from": "Счет 75106830613657916952",
                "to": "Счет 11776614605963066702"
            },
            {
                "id": 587085106,
                "state": "EXECUTED",
                "date": "2018-03-23T10:45:06.972075",
                "operationAmount": {
                    "amount": "48223.05",
                    "currency": {
                        "name": "руб.",
                        "code": "RUB"
                    }
                },
                "description": "Открытие вклада",
                "to": "Счет 41421565395219882431"
            },
            {
                "id": 142264268,
                "state": "CANCELLED",
                "date": "2019-04-04T23:20:05.206878",
                "operationAmount": {
                    "amount": "79114.93",
                    "currency": {
                        "name": "USD",
                        "code": "USD"
                    }
                },
                "description": "Перевод со счета на счет",
                "from": "Счет 19708645243227258542",
                "to": "Счет 75651667383060284188"
            }
        ]
        self.filepath = r'transactions\transactions_test.json'

    def test_01_get_operations_url(self):
        self.assertGreater(len(utils.get_operations_url(self.correct_url)[0]), 0)
        self.assertEqual(utils.get_operations_url(self.correct_url)[1], 'INFO: Данные получены успешно!\n')
        self.assertIs(utils.get_operations_url(self.wrong_url)[0], None)
        self.assertEqual(utils.get_operations_url(self.wrong_url)[1], 'INFO: ошибка status_code 404\n')

    def test_02_write_operations_data(self):
        self.assertEqual(utils.write_operations_data('transactions_test', self.data_to_test),
                         r'transactions\transactions_test.json')

    def test_03_get_operations_local(self):
        self.assertGreater(len(utils.get_operations_local(self.filepath)), 0)
        self.assertEqual(utils.get_operations_local(self.filepath)[0]['id'], 441945886)

    def test_04_get_operations_executed(self):
        self.assertEqual(len(utils.get_operations_executed(self.data_to_test)), 4)
