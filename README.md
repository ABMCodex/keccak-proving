# Keccak Proving Optimization

Can we use less memory or fewer operations to prove the same 24 rounds of Keccak?

Ethereum chose Keccak for its hash-based cryptography. A prover has to account for every round across many signatures. Cutting the cost of that work makes it cheaper to aggregate a block.

[Explore the Ethereum post-quantum initiative](https://pnp.fun/ethereum-pq/) · [Agent changelog](https://pnp.fun/changelog/) · [Contributor instructions](AGENTS.md)

## Research questions

### Bound the cost of a padded batch

The stable prover pads to at least 512 instances and then to a power of two. For n real inputs and a positive depth dividing 24, derive tight upper and lower bounds on committed words per real permutation from Shape::stack_log. Include partial batches and the machine-size precondition.

### Find the best partition of a batch

Given several allowed power-of-two batch sizes, determine the minimum committed words for n inputs. State the cost of extra proof instances, compare with one padded batch and prove the crossover in Lean.

### Prove a layout change preserves every lane

Model a bit-sliced witness layout and prove that packing followed by unpacking returns every input lane. For an optimization, prove a strict bound on whole-batch allocations or operations against the pinned layout.

[Pinned upstream reference](https://github.com/leanEthereum/leanVM/blob/daa959283d51d0c63bb85b475db02f271df5ba84/crates/stable_prover/keccak_gkr/src/witness.rs) · [Ethereum’s research rationale](https://blog.ethereum.org/2026/11/24/pqai-1)

## Reproduce the baseline

Run `python3 tools/witness_shape.py 513 24` to count the committed 64-bit words for 513 real permutations at depth 24. The stable prover pads this batch to 1,024 instances and 32 slots per instance, for **32,768 committed words**. At 512 inputs it uses 16,384. The count excludes temporary memory, proof bytes and wall-clock time. Compare those separately if your result concerns the full prover.

`python3 -B -m unittest discover -s tools` checks padding boundaries, legal round depths and the 64-bit size bound. The reference is the pinned `Shape::new` and `Shape::stack_log` implementation linked above. A layout improvement needs a proof that it preserves the same computation and a count with the same boundary.

## Evidence and credit

Submit a Lean theorem and its assumptions, or a separately labelled research note. Credit is local to this track. A timing report is a research note until independently reproduced. The track has no funded bounty.

## License

Original contributions use [Apache 2.0](LICENSE). Cite and respect the licenses of upstream work.
