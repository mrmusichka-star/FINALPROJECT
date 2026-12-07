import time

C1 = "\033[38;5;51m"
C2 = "\033[38;5;45m"
C3 = "\033[38;5;39m"
C4 = "\033[38;5;99m"
C5 = "\033[38;5;135m"
C6 = "\033[38;5;213m"
C7 = "\033[38;5;220m"
C8 = "\033[38;5;82m"
GRAY = "\033[38;5;240m"
RESET = "\033[0m"
BOLD = "\033[1m"

logo = [
    f"{GRAY}╔══════════════════════════════════════════════════════════════════════════════════════════════════════╗{RESET}",
    f"{GRAY}║                                                                                                      ║{RESET}",
    f"{GRAY}║ {C1}{BOLD}██╗{C2}{BOLD}██████╗{C3}{BOLD} ███████╗{C4}{BOLD}  {C5}{BOLD}██████╗{C6}{BOLD} ██████╗{C7}{BOLD} ███╗   ███╗{C8}{BOLD}███╗   ███╗{C1}{BOLD}██╗   ██╗{C2}{BOLD}███╗   ██╗{C3}{BOLD}██╗{C4}{BOLD}████████╗{C5}{BOLD}██╗   ██╗{RESET} {GRAY} ║{RESET}",
    f"{GRAY}║ {C2}{BOLD}██║{C3}{BOLD}██╔══██╗{C4}{BOLD}██╔════╝{C5}{BOLD} {C6}{BOLD}██╔════╝{C7}{BOLD}██╔═══██╗{C8}{BOLD}████╗ ████║{C1}{BOLD}████╗ ████║{C2}{BOLD}██║   ██║{C3}{BOLD}████╗  ██║{C4}{BOLD}██║{C5}{BOLD}╚══██╔══╝{C6}{BOLD}╚██╗ ██╔╝{RESET} {GRAY} ║{RESET}",
    f"{GRAY}║ {C3}{BOLD}██║{C4}{BOLD}██████╔╝{C5}{BOLD}███████╗{C6}{BOLD} {C7}{BOLD}██║     {C8}{BOLD}██║   ██║{C1}{BOLD}██╔████╔██║{C2}{BOLD}██╔████╔██║{C3}{BOLD}██║   ██║{C4}{BOLD}██╔██╗ ██║{C5}{BOLD}██║{C6}{BOLD}   ██║    {C7}{BOLD}╚████╔╝ {RESET} {GRAY} ║{RESET}",
    f"{GRAY}║ {C4}{BOLD}██║{C5}{BOLD}██╔══██╗{C6}{BOLD}╚════██║{C7}{BOLD} {C8}{BOLD}██║     {C1}{BOLD}██║   ██║{C2}{BOLD}██║╚██╔╝██║{C3}{BOLD}██║╚██╔╝██║{C4}{BOLD}██║   ██║{C5}{BOLD}██║╚██╗██║{C6}{BOLD}██║{C7}{BOLD}   ██║     {C8}{BOLD}╚██╔╝  {RESET} {GRAY} ║{RESET}",
    f"{GRAY}║ {C5}{BOLD}██║{C6}{BOLD}██║  ██║{C7}{BOLD}███████║{C8}{BOLD} {C1}{BOLD}╚██████╗{C2}{BOLD}╚██████╔╝{C3}{BOLD}██║ ╚═╝ ██║{C4}{BOLD}██║ ╚═╝ ██║{C5}{BOLD}╚██████╔╝{C6}{BOLD}██║ ╚████║{C7}{BOLD}██║{C8}{BOLD}   ██║      {C1}{BOLD}██║   {RESET} {GRAY} ║{RESET}",
    f"{GRAY}║ {C6}{BOLD}╚═╝{C7}{BOLD}╚═╝  ╚═╝{C8}{BOLD}╚══════╝{C1}{BOLD}  {C2}{BOLD}╚═════╝{C3}{BOLD} ╚═════╝{C4}{BOLD} ╚═╝     ╚═╝{C5}{BOLD}╚═╝     ╚═╝{C6}{BOLD} ╚═════╝{C7}{BOLD} ╚═╝  ╚═══╝{C8}{BOLD}╚═╝{C1}{BOLD}   ╚═╝      {C2}{BOLD}╚═╝   {RESET} {GRAY} ║{RESET}",
    f"{GRAY}║                                                                                                      ║{RESET}",
    f"{GRAY}╚══════════════════════════════════════════════════════════════════════════════════════════════════════╝{RESET}",
]


def init_logo(delay):
    for line in logo:
        print(line)
        time.sleep(delay)

