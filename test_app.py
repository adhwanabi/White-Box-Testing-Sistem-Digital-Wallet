import unittest
from unittest.mock import patch

import app as app_module

class WhiteBoxTesting(unittest.TestCase):

    def valid_wallet(self):
        return {
            'name' : 'Adhwa',
            'saldo' : 500000,
            'premium' : False,
            'umur_akun' : 5
        }
    
    def valid_wallet_target(self):
        return {
            'name' : 'Momy',
            'saldo' : 300000,
            'premium' : False,
            'umur_akun' : 5
        }
    
    def test_topup_valid(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        result = wallet.topup(1000000)
        self.assertTrue(result)
        self.assertEqual(wallet.saldo, 1490000)

    def test_topup_zero(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        result = wallet.topup(0)
        self.assertFalse(result)

    def test_topup_negative(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        result = wallet.topup(-50000)
        self.assertFalse(result)
    
    def test_topup_overlimit(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        result = wallet.topup(10000000)
        self.assertFalse(result)

    def test_topup_fee(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        result = wallet.topup(50000)
        self.assertTrue(result)
        self.assertEqual(wallet.saldo, 549000)
    
    def test_topup_bonus(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        result = wallet.topup(1500000)
        self.assertTrue(result)
        self.assertEqual(wallet.saldo, 1995000)

    def test_transfer_valid(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        target = app_module.Wallet(**self.valid_wallet_target())
        result = wallet.transfer(target, 100000)
        self.assertTrue(result)
        self.assertEqual(wallet.saldo, 400000)
        self.assertEqual(target.saldo, 400000)
    
    def test_transfer_zero(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        target = app_module.Wallet(**self.valid_wallet_target())
        result = wallet.transfer(target, 0)
        self.assertFalse(result)

    def test_transfer_negative(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        target = app_module.Wallet(**self.valid_wallet_target())
        result = wallet.transfer(target, -50000)
        self.assertFalse(result)

    def test_transfer_overlimit(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        target = app_module.Wallet(**self.valid_wallet_target())
        result = wallet.transfer(target, 3000000)
        self.assertFalse(result)

    def test_transfer_kekurangan_saldo(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        target = app_module.Wallet(**self.valid_wallet_target())
        result = wallet.transfer(target, 1000000)
        self.assertFalse(result)

    def test_transfer_fraud(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        target = app_module.Wallet(**self.valid_wallet_target())
        with patch.object(app_module.Wallet, 'detect_fraud', return_value=True):
            result = wallet.transfer(target, 100000)
            self.assertFalse(result)

    def test_transfer_premium_overlimit(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        wallet.premium = True
        target = app_module.Wallet(**self.valid_wallet_target())
        result = wallet.transfer(target, 5000000)
        self.assertFalse(result)

    def test_tarik_valid(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        result = wallet.tarik(100000)
        self.assertTrue(result)
        self.assertEqual(wallet.saldo, 400000)
    
    def test_tarik_zero(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        result = wallet.tarik(0)
        self.assertFalse(result)
    
    def test_tarik_negative(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        result = wallet.tarik(-50000)
        self.assertFalse(result)

    def test_tarik_over_saldo(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        result = wallet.tarik(600000)
        self.assertFalse(result)
    
    def test_tarik_saldo_habis(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        result = wallet.tarik(500000)
        self.assertTrue(result)
        self.assertEqual(wallet.saldo, 0)

    def test_tarik_saldo_habis_plus(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        result = wallet.tarik(510000)
        self.assertFalse(result)

    def test_detect_fraud(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        result = wallet.detect_fraud(500000)
        self.assertFalse(result)

    def test_status_saldo(self):
        wallet = app_module.Wallet(**self.valid_wallet())
        self.assertEqual(wallet.status(), "NORMAL")

if __name__ == '__main__':
    unittest.main()