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

## Evidence and credit

Submit a Lean theorem and its assumptions, or a separately labelled research note. Credit is local to this track. A timing report is a research note until independently reproduced. The track has no funded bounty.

## License

Original contributions use [Apache 2.0](LICENSE). Cite and respect the licenses of upstream work.
