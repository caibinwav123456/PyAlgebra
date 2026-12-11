# PyAlgebra — Deterministic Zero-Overhead CAS Kernel

A high-performance, zero-dependency Computer Algebra System (CAS) kernel engineered in pure Python as a deterministic architectural prototype for native C++ migration.

Built on strict **Design-by-Contract (DbC)** invariants, **Copy-On-Write (CoW)** persistent data structures, and **O(1) bitwise/matrix dispatch**, `PyAlgebra` eliminates runtime type-checking (`isinstance` / RTTI) overhead and recursive coercion bottlenecks across exact algebraic towers.

---

## Core Architectural Principles

* **Pimpl & Type-Erasure Firewall (`Ring` vs. `AlgebraicWrapper`)**: Separates outer polymorphic safety shells (`Ring`, `EuclideanRing`, `DivisionRing`, `CompRing`) from raw immutable mathematical kernels (`NilType`, `IntType`, `RatType`, `RatCplxType`, `PolyType`, `PolyFracType`).
* **Maximal Collapse Invariant**: Every kernel node sealed beneath a `Ring` shell outside active promotion/demotion pipelines is guaranteed to be maximally collapsed down to its lowest valid domain tier with the `UNFALLBACK` lifecycle bit stripped.
* **O(1) Coercion Matrix (`TypeGraph`)**: Replaces recursive inheritance chains and dynamic casting with a pre-bootstrapped 2D adjacency matrix (`[src_domain][dst_domain]`) and 1D fallback vector, mapping directly to `constexpr` compile-time function pointer tables in C++.
* **Hardware-Style Bitwise State Machines (`FlagsEnum`)**: Tracks algebraic capabilities (`EUCLIDEAN`, `DIVISION`, `COMPOSITE`) and node lifecycle states (`UNNORMALIZED`, `UNFALLBACK`, `UNSORTED`, `UNALIGNED_FOR_VARMAP`) via orthogonal power-of-two bitmasks.
* **Persistent Topological Chains (`BaseList`)**: Manages multivariate polynomial variable hierarchies via immutable linked-list spines with structural suffix sharing (`hinge`) and direct constructor cloning (`get_copy`), preventing pointer aliasing without `copy` module reflection overhead.
* **Pointer-Identity LRU Caching (`IdentityLRUCache`)**: Accelerates top-level domain promotions using physical object identity (`is` / pointer matching) with strong reference anchoring to prevent memory address reuse hazards.
* **Lazy Virtual Page-Fault Factory (`TypeFactory`)**: Uses an O(1) Look-Up Table (`_LUT`) with on-demand dynamic module linking (`importlib`), eliminating circular import deadlocks during package bootstrap.

---

## Algebraic Coercion Tower

| Level | Enum | Domain | Mathematical Structure | Guaranteed Traits |
| :--- | :--- | :--- | :--- | :--- |
| `0` | `DomainLevel.NIL` | Universal Annihilator | Trivial Zero Ring | — |
| `1` | `DomainLevel.INT` | Rational Integers ($\mathbb{Z}$) | Euclidean Domain (Char 0) | `EUCLIDEAN` |
| `2` | `DomainLevel.RAT` | Rational Numbers ($\mathbb{Q}$) | Field of Fractions | `DIVISION` |
| `3` | `DomainLevel.CPLX` | Gaussian Rationals ($\mathbb{Q}(i)$) | Quadratic Field Extension ($i^2 = -1$) | `DIVISION` |
| `4` | `DomainLevel.POLY` | Multivariate Polynomials ($R[x_1, \dots, x_n]$) | Composite Euclidean Extension | `EUCLIDEAN \| COMPOSITE` |
| `5` | `DomainLevel.FRAC` | Rational Functions ($R(x_1, \dots, x_n)$) | Composite Field of Fractions | `DIVISION \| COMPOSITE` |

---

## Repository Layout

* `AlgebraError.py` — Zero-based, hardware-aligned integer error code matrix (`Enum`) for O(1) deterministic fault reporting.
* `Utility.py` — Design-by-Contract `verify()` assertions, `TRACE_LOG` telemetry, and `AlgebraVerifyFail` stack-frame unrolling.
* `FlagsEnum.py` / `WrapperFlags.py` / `TraitFlags.py` — Orthogonal power-of-two bitmask enumerations.
* `DomainLevel.py` — Coercion tower hierarchy and pre-compiled O(1) trait jump tables.
* `BaseList.py` — Immutable persistent linked list for multivariate dimensional alignment (`zip`, `hinge`, `get_copy`).
* `SpecialCache.py` — Transient topological context carrier across type-erasure boundaries.
* `CommStruct.py` — Identity-based `IdentityLRUCache` container template.
* `RingType.py` — Abstract mathematical interfaces (`CriticalElementIntf`, `ReductionIntf`, `DivisionTrait`, `EuclideanTrait`).
* `AlgebraicWrapper.py` / `WrapperEx.py` — Abstract kernel base classes and C3 MRO trait hybrids.
* `Ring.py` / `RingEx.py` / `RingUtils.py` — Polymorphic Pimpl shells and container wrapping pipelines.
* `NilType.py` / `IntType.py` / `GaussianInt.py` / `RatType.py` / `RatCplxType.py` — Scalar, Gaussian integer ($\mathbb{Z}[i]$), rational ($\mathbb{Q}$), and Gaussian rational ($\mathbb{Q}(i)$) kernels.
* `PolyEngine.py` / `PolyMath.py` / `PolyType.py` / `PolyFracType.py` — Multivariate polynomial ALU (`VarMgr`, Cauchy diagonal windowing, streaming division) and rational function fields.
* `Reduction.py` / `MCD.py` — Multivariate GCD, LCM, primitive-part content extraction, and Bézout coefficient reduction engine.
* `TypeFactory.py` / `TypeGraph.py` — O(1) lazy class loader and directed coercion routing graph.

---

## Documentation

* **[API Reference (Markdown)](./PyAlgebra/docs/md/API.md)** — Auto-generated module, class, and method specification extracted directly from source docstrings.
* **[Algebra CAS Kernel Manual (PDF)](./PyAlgebra/docs/latex/algebracaskernel.pdf)** — Typeset technical reference manual compiled via Sphinx and XeLaTeX, complete with module index and general symbol index.

---

## Building Documentation from Source

```bash
# Generate HTML documentation
sphinx-build -b html docs/source docs/build/html -E

# Generate typeset PDF manual (requires TeX Live / XeLaTeX)
sphinx-build -M latexpdf docs/source docs/build -E

# Export GitHub-flavored Markdown API reference
pydoc-markdown > API.md
```
