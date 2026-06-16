import logging
import re

# ================= LOGGING =================

logging.basicConfig(
    filename="momo_transactions.log",
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


# ================= CUSTOM EXCEPTIONS =================

class InvalidAmountError(Exception):
    """Lỗi khi số tiền <= 0"""
    pass


class InsufficientBalanceError(Exception):
    """Lỗi khi số dư không đủ"""
    pass


# ================= WALLET =================

class Wallet:
    """Quản lý ví MoMo"""

    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        """
        Nạp tiền vào ví
        """

        if amount <= 0:
            raise InvalidAmountError

        self.balance += amount

        logging.info(
            f"Deposit successful: +{amount} VND. "
            f"Current Balance: {self.balance}"
        )

    def transfer(self, phone, amount):
        """
        Chuyển tiền
        """

        if amount <= 0:
            raise InvalidAmountError

        if amount > self.balance:
            raise InsufficientBalanceError

        if amount >= 10_000_000:
            logging.warning(
                f"High value transaction detected: "
                f"{amount} VND to {phone}"
            )

        self.balance -= amount

        logging.info(
            f"Transfer successful: -{amount} VND "
            f"to {phone}. Current Balance: {self.balance}"
        )

    def get_balance(self):
        """
        Lấy số dư hiện tại
        """

        logging.info(
            f"Balance checked. Current Balance: {self.balance}"
        )

        return self.balance


# ================= MENU FUNCTIONS =================

def deposit_money(wallet):
    print("\n--- NẠP TIỀN VÀO VÍ ---")

    while True:
        try:
            amount = int(input("Nhập số tiền cần nạp: "))

            wallet.deposit(amount)

            print(
                f"\nNạp tiền thành công: +{amount:,} VND"
            )
            print(
                f"Số dư hiện tại: "
                f"{wallet.balance:,} VND"
            )
            break

        except ValueError:
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

            logging.error(
                "ValueError: Invalid numeric input "
                "for deposit."
            )

        except InvalidAmountError:
            print(
                "Lỗi: Số tiền giao dịch "
                "phải lớn hơn 0."
            )

            logging.error(
                f"InvalidAmountError: "
                f"Attempted to process {amount} VND."
            )


def transfer_money(wallet):
    print("\n--- CHUYỂN TIỀN ---")

    phone = input(
        "Nhập số điện thoại người nhận: "
    )

    if not re.fullmatch(r"\d{10}", phone):
        print("Số điện thoại không hợp lệ.")
        return

    try:
        amount = int(
            input("Nhập số tiền cần chuyển: ")
        )

        wallet.transfer(phone, amount)

        print(
            f"\nChuyển tiền thành công tới "
            f"{phone}"
        )

        print(
            f"Số tiền đã chuyển: "
            f"{amount:,} VND"
        )

        print(
            f"Số dư còn lại: "
            f"{wallet.balance:,} VND"
        )

    except ValueError:

        print(
            "Lỗi: Vui lòng nhập số tiền hợp lệ."
        )

        logging.error(
            "ValueError: Invalid numeric input "
            "for transfer."
        )

    except InvalidAmountError:

        print(
            "Lỗi: Số tiền giao dịch "
            "phải lớn hơn 0."
        )

        logging.error(
            f"InvalidAmountError: "
            f"Attempted to process {amount} VND."
        )

    except InsufficientBalanceError:

        print(
            "\nGiao dịch thất bại: "
            "Số dư của bạn không đủ."
        )

        print(
            f"Số dư hiện tại: "
            f"{wallet.balance:,} VND"
        )

        logging.error(
            f"InsufficientBalanceError: "
            f"Attempted to transfer {amount} VND "
            f"with balance {wallet.balance} VND."
        )


def show_balance(wallet):
    print("\n--- SỐ DƯ VÍ MOMO ---")

    balance = wallet.get_balance()

    print(
        f"Số dư hiện tại: "
        f"{balance:,} VND"
    )


def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("====================================")


def main():

    wallet = Wallet()

    while True:

        display_menu()

        choice = input(
            "Chọn chức năng (1-4): "
        )

        match choice:

            case "1":
                deposit_money(wallet)

            case "2":
                transfer_money(wallet)

            case "3":
                show_balance(wallet)

            case "4":

                logging.info(
                    "System shutdown"
                )

                print(
                    "\nCảm ơn bạn đã sử dụng dịch vụ."
                )

                break

            case _:
                print(
                    "Lựa chọn không hợp lệ."
                )


if __name__ == "__main__":
    main()