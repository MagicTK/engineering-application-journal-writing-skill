# Naming process variables, operations and diagnostic modules

First describe the computation in one ordinary sentence. If two substantially different computations fit the same description, specify what distinguishes them.

| Level | Evidence to inspect | Revision test |
|---|---|---|
| Quantity | Instrument, unit, index, observation time, scope and provenance | Can the reader distinguish a run from a window, a sample or an operating condition? |
| Verb | Agent, object and result | Withholding a measurement in training differs from losing a sensor signal. Altering model inputs does not establish a plant intervention. |
| Operation | Axis, normalization domain, weights, shape and self-inclusion | Averaging, concatenation, attention and interpolation require different evidence. |
| Submodule | Input source, relation, destination and training or inference role | Name the two measurement sets and the assessment performed on each. A frozen state alone gives little information about purpose. |
| Module or contribution | Industrial constraint, diagnostic decision and control experiment | Reject names that imply a new mechanism, faster inference or improved generalization without evidence. |

## Literature and first use

Read three to five engineering papers on the problem. For intersecting challenges cover both and their interaction. Check two or three original method papers for the operator. Record the title, section or figure, exact term, scope and difference from the present computation. Flag abstract-only evidence. Separate a documented name, a descriptive combination of established words and a new author definition. Never attribute the full combination to a source that supports only one part.

When a new concept is central, define its domain, give an example and a counterexample, and trace it through the equations and evaluation. Add a small diagram when it actually clarifies the distinction. Prefer a short literal description for an isolated metaphor. Keep baseline names, source titles and technically justified terms such as a linear probe, a validation fold or a pressure response.

## Two attention mechanisms

* When an entire rate group is masked and keys and values come exclusively from patches of other groups, **Cross-Rate Attention** describes the domain of the computation. State how the target variable, rate group and time form the query.
* When the inputs are window summaries, **Attention Across Observed Variables** can be appropriate. For an index set that includes the query variable, write “For each variable, the attention weights sum to one over all variables observed in the same window, including the variable itself.” A restriction to other sampling rates would be inaccurate.
* Keep donor only when a defined selection or transfer rule identifies which object supplies which value to which target and under what restrictions. The presence of an attention weight alone is insufficient.

## Verify the verb against the recorded decision

* In multiclass diagnosis, compare the true and predicted states. If any fault prediction constitutes an alarm, a true fault classified as normal is a miss. A normal window labeled faulty is a false alarm. A fault classified as a different fault counts as a detection and a classification error. Apply a separate alarm threshold when the system uses one.
* Use *detect* for finding a fault and *correctly identify the fault* for assigning the correct class. Describe an offline prediction as “The classifier labeled the window as faulty.” Claims about operator action require records of that action.
* A reduction in the total number of misses measures a net change. To describe individual corrections, match predictions by run, true state and time boundaries. Separate misses that became correct diagnoses from misses that became other fault labels. Count new misses and false alarms separately. Without paired records, report only marginal totals.
* Resolve ambiguous nouns at first use. A support set provides labeled training records. Interval statistics describe counts, timing and amplitudes. A query vector is a model input. Class probabilities are predictions. Check these distinctions in algorithms, captions and figure labels.

## Verification

For every decision record the location, old term, governing equation or definition, source scope, revision, rationale and rendered page. Trace active inputs from the root manuscript. Check figures visually as well as captions, algorithms, tables, supplements and the final publication proof. Separate unused copies from active inputs. Preserve citation keys, internal labels, file names and record IDs. Recheck the mapping in both directions. Refer any change to the observation domain, evaluation protocol or claim back to scientific review.
