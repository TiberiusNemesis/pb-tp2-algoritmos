"""Print a recursive ruler of order n, from 0 to 2**n."""

import argparse


def ruler(order):
    if order < 0:
        raise ValueError("Order must be non-negative")

    def ticks(length):
        if length == 0:
            return
        yield from ticks(length - 1)
        yield "-" * length
        yield from ticks(length - 1)

    # The endpoints are labelled; intermediate ticks come in position order.
    return "\n".join([f"{'-' * order} 0", *ticks(order), f"{'-' * order} {2 ** order}"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int, nargs="?", default=4)
    args = parser.parse_args()
    print(ruler(args.order))
