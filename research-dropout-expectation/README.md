# Dropout: Averaging Over Masks Recovers the Input

Intermediate | research-papers | regularization | dropout

### The problem, from first principles

Dropout is random, so a single forward pass is noisy. The paper's key claim is that the average over many dropout masks behaves like the un-dropped network with the right scaling. This question checks that claim numerically.

### From theory to code

Implement `dropout_expectation(x, p, n_samples, rng)` that draws `n_samples` masks, applies inverted dropout to each, and returns the mean.

### Constraints

- `rng` is a `numpy.random.Generator`.
- `n_samples` is a positive integer.

### Hints

<details>
<summary>Hint 1</summary>

Draw all masks at once with `rng.random((n_samples,) + x.shape) >= p`, then average over axis 0.

</details>
