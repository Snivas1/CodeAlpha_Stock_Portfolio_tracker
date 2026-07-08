from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)


def print_title():
    """Display the application title."""

    print(Fore.CYAN + "=" * 55)
    print(Fore.BLUE + Style.BRIGHT + "      📈 CODEALPHA STOCK PORTFOLIO TRACKER")
    print(Fore.CYAN + "=" * 55)


def print_success(message):
    """Display success message."""

    print(Fore.GREEN + f"\n✅ {message}")


def print_error(message):
    """Display error message."""

    print(Fore.RED + f"\n❌ {message}")


def print_warning(message):
    """Display warning message."""

    print(Fore.YELLOW + f"\n⚠ {message}")


def print_info(message):
    """Display information message."""

    print(Fore.CYAN + f"\nℹ {message}")
    