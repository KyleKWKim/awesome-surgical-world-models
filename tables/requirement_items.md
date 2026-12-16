# Requirement items (Supplementary File S2)

`requirement_items.csv` records, for every row of Supplementary Tables S1 and S2, what the sources of that row report under the six requirements of the article (R1–R6). It replaces the three-level ratings (met, partially met, not met) of earlier versions. Each requirement is divided into items that can be checked against a source: 19 items, 55 rows, 1,045 entries.

## Columns

| Column | Content |
|---|---|
| `table`, `row`, `system` | Supplementary Table (S1 or S2), row number, row name |
| `requirement`, `item`, `item_label` | R1–R6 and the item under it |
| `value` | one of the values below |
| `detail` | what the source reports, in a few words, with numbers where given |
| `source`, `source_version` | the citation key of the source that supplies the entry, and the version read |
| `location` | page of that version (PDF page), with figure or table where useful; section names for web pages and model cards |

## Items

| Item | Requirement | Recorded when |
|---|---|---|
| 1a Robot action as input | R1 | the system takes the robot's action (joint, Cartesian, or commanded kinematics) as input |
| 1b Closed-loop use in the system | R1 | a policy, planner, or operator acted inside the system and its output set the next action |
| 1c Outcome of closed-loop use scored | R1 | the outcome of that use was scored (success, reward, error, or a learned classifier) |
| 2a Deformation, 2b Separation by cutting, 2c Bleeding, 2d Energy effect | R2 | the phenomenon is modelled (physics engine), or the source states or measures it as a result of the model |
| 2e Tissue response scored | R2 | the source scores tissue response on a stated measure or by expert rating |
| 3a Endoscopic images as output | R3 | the system outputs endoscopic images |
| 3b Compared with real endoscopic video on a reported measure | R3 | output images are compared with real endoscopic video on a named measure |
| 4a Start from a chosen state | R4 | any state; recorded frames or states only; or not |
| 4b Different actions or conditions from one state | R4 | the source shows different actions, policies, or conditions applied from one state |
| 4c Failure states produced | R4 | the system produces states after a failed or erroneous action |
| 5a Success, 5b Damage, 5c Safety signal from the system | R5 | the system computes the signal |
| 6a Physical response checked against measurement | R6 | predicted force, deformation, or geometry is compared with measurement |
| 6b Policy-ranking fidelity with a real robot | R6 | agreement between in-model and real-robot outcomes of several policies is reported |
| 6c Real-robot execution | R6 | a policy trained in the system, or a plan computed in it, was executed on a real robot |

## Values

`yes`; `no`; `not reported`; `by construction`; `recorded frames` or `recorded states` (4a); `n/a`.

## Recording rules

1. `yes` only where the source states, shows in a figure caption, or measures the item; the location is given.
2. `no` where the source states the contrary, or where the system cannot represent the item (a rigid-body engine for 2a–2d; no image output for 3b).
3. `not reported` where the version read holds no such statement. The full text was searched for the terms of the item (for example action, closed loop, success, deformation, cutting, bleeding or blood, cautery, coagulation, thermal or smoke, FVD, SSIM, PSNR, LPIPS, L1, first or initial frame, randomization, failure, reward, Pearson, MMRV, real robot, dVRK, transfer) and the hits were read.
4. `by construction` in a physics engine: the robot command drives the simulation (1a), its state can be set and its parameters changed (4a, 4b), failure states are reachable (4c), and success and contact signals can be computed from the simulator state (5a, 5c), as can damage where tissue is represented (5b).
5. For a learned model, 1a is `yes` only for the robot's action; a surrogate (latent action, image-plane trajectory, scene graph, symbolic state, text) is `no`, with the surrogate named in `detail`.
6. `n/a` where the item presupposes one recorded as `no` (3b when 3a is `no`; 1c when 1b is `no`).
7. A row that groups several systems is `yes` if any of them is; `detail` names which.
8. Evidence of a host simulator is not credited to a learned model; for models learned from simulator data, entries refer to the learned model.
9. A phenomenon rated only together with others (for example an "environment response" score) is recorded under 2e and not under 2a–2d.

The grouping of items under the six requirements is that of the article. The entries were recorded from the versions listed in `source_version`, read in December 2026. The five rows added by the final search of December 2026 (SurgGenesis, SAGA, ColonoWorld, SlipWM, SurgReact) were recorded in the same month under the same rules. The row of KineState-SWAM was read again in full in the same month and five of its entries were corrected (1a, 2a, 2e, 4a, 4b). Six further rows were added in the same month, when the search was run again in every database of the earlier searches (Surg-UniWorld, SurgDiff, KVLR, OcularWorldSim, OCT-DeformNet, Robertshaw et al.); they were recorded under the same rules. SurgDiff was first recorded from its abstract and then again from the full text of the published paper, which changed five entries (2a, 3b and 4b to yes, with the details of 1a and 2b). For OcularWorldSim, items 3a and 3b refer to video from the operating microscope, the counterpart of endoscopic video in cataract surgery.

## Counts used in the article

Over the 41 rows of Supplementary Table S2: 3b is `yes` in 24 rows; 1a, 1b, and 1c are all `yes` in 10 rows; 2a–2d are never all `yes`; 2c and 2d are never `yes`; 5b is never `yes`; 6a is `yes` in 2 rows, neither of them a model learned from surgical recordings of manipulation (SlipWM: the predicted advance of a robotic colonoscope tip against an electromagnetic tracker in phantoms, with no tissue response measured; OCT-DeformNet: the predicted surface of phantoms and ex vivo tissue under robotic palpation against optical coherence tomography on a bench, with its plans not executed); 6b is `yes` in 2 rows; 6c is `yes` in 6 rows, two of them for navigation.
