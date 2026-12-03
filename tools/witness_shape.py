"""Committed stack words for leanVM's stable Keccak prover on a 64-bit target."""
import argparse


def next_power_of_two(value):
    return 1 << (value - 1).bit_length()


def committed_words(instances, depth):
    """Match Shape::new, slots, slot_log and stack_log at upstream daa95928."""
    if instances < 0 or depth <= 0 or 24 % depth:
        raise ValueError("use a nonnegative batch and a positive divisor of 24")
    padded = next_power_of_two(max(512, instances))
    lanes = 25 * (24 // depth)
    words = padded * next_power_of_two(lanes)
    if words >= 1 << 64:
        raise ValueError("the stack exceeds the pinned 64-bit shape bound")
    return words


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("instances", type=int)
    parser.add_argument("depth", type=int, help="rounds between committed states")
    args = parser.parse_args()
    try:
        words = committed_words(args.instances, args.depth)
    except ValueError as error:
        parser.error(str(error))
    print(f"{words:,} committed words for {args.instances:,} real permutations at depth {args.depth}")
