# Changelog

Additions and corrections to the literature tables, the role map, and the schema, newest first.

## 2026-12-29 (one reference title, README summary)

- **SurgSora.** The reference carries the title of the MICCAI 2025 paper, "SurgSora: object-aware diffusion model for controllable surgical video generation" (`references/references.bib` and the list of the README). The entry had the title of the first arXiv version.
- **README.** The summary paragraph follows the abstract of the article ("these recordings lack").
- **No row, value, or count changes.**

## 2026-12-29 (force recorded on tissue and on phantoms)

- **S3 note, correction.** The note said that no recording of force on ex vivo tissue was public. The raw-chicken recordings of Yang et al. (J. Med. Robot. Res. 9, 2440008; Zenodo 21041361, CC BY 4.0, 40 files) are: stereo video, set-point and measured state of one dVRK arm, and force. They were made to estimate force and stay outside the table, which lists datasets used for world models or policy learning. The paper was read in full and two files were read in full.
- **S3, one row added.** Scheikl et al. (IEEE Robot. Autom. Lett. 9, 5338-5345; Zenodo 12625709, CC BY 4.0), demonstrations used to train policies, with a six-axis wrench in all four real-robot tasks. Force is partial, because neither the paper nor the release states where it was measured. 400 recordings counted in the release (250, 50, 50, and 50).

## 2026-12-18 (repository renamed)

- The repository is renamed from `surgical-world-model-tables` to `awesome-surgical-world-models`; GitHub forwards the old address. The README title and `CITATION.cff` use the new name. No other file changes.

## 2026-12-18 (public companion repository)

- **No row, value, or count changes.** The tables, the requirement items, and the schema are those of the article as submitted.
- **README.** Rewritten as the public entry point: the article, the six requirements, the seven roles, lists of the surgical world models, physics-based simulators, public datasets, and related reviews with links to each source, and a table that gives the number of every file in the article (Supplementary Tables 1, 4, 6, 7, 8, and 9, Supplementary Data 1 and 2). File names and the internal labels S1 to S5 are kept so that existing links and scripts keep working.
- **Paper lists.** `scripts/build_paper_list.py` builds the lists of the README from the tables and `references/references.bib` (the 150 references cited in the tables, copied from the bibliography of the article). `tables/related_reviews.tex` holds the rows of Supplementary Table 1 of the article.
- **Figures and PDF.** `figures/` (the role map, the data figure, and the schema figure) and `tables/supplementary_tables_S1-S4.pdf` are removed: they were drawings of earlier drafts, and the PDF had not been rebuilt since the changes of December 2026. The figures of the article and its Supplementary Information will be added on publication.
- **Governance checklist.** The row on regulatory evidence adds the FDA draft guidance of September 2026 on robotically assisted surgical devices and the FDA discussion paper of November 2026 on autonomous and remote teleoperation capabilities, as in Supplementary Table 9 of the article (added there on 2026-12-18); the two documents are added to its references.
- **Contributions.** `CONTRIBUTING.md`, issue templates for a suggested paper and a correction, and `CITATION.cff` added.

## v4, 2026-12-17 (use of the term world model)

- **Wording only; no row, value or count changes.** The article keeps its narrower sense of world model (a learned model that takes the state and an action the agent can choose and predicts the next state) and now acknowledges that the term is also used for video generation models conditioned on text or on no control signal. Systems are no longer judged as "not a world model" or as "generators"; the tables name the input each system takes. S2: the caption reads "surgical world models and conditioned video generation models", the first group is headed "Conditioned on text or on nothing" (was "Generators without an action"), and the assessment of SAW reads "lowest CD-FVD of the four models compared in its source" (was "best controllable generator"; checked against Table 1 of arXiv 2603.13024).
- **Role map.** `figures/role_map.pdf` and `.png` are replaced by the current Fig. 2 of the article, whose dagger reads "input is text or no action" (the earlier file said "generator without action input, not a world model"). Its empty roles are drawn as red cells.
- **Cosmos-H-Surgical checked in the full text (arXiv 2512.23162v4).** Its policies (GR00T N1.5, with pi0.5 in the supplement of the source) are scored by action error on 40 held-out real teleoperated episodes and are not run on the robot, so "offline; no real-robot trials" stands; the abstract's "on a real surgical robot platform" refers to where the data were recorded. The text condition describes the surgical action (for example "left needle driver passes needle to right needle driver"), together with the first frame.
- **Role (e) renamed on the role map** (same day). The roles are now defined by where the model is used, not by what its output stands in for. Column (e) of `figures/role_map.*` reads "Inside the policy" (was "World–action model"): there the world model is trained together with an action output and the joint model, which its authors call a world–action model, serves as the policy. The group of S2 keeps the authors' name. No row, value or count changes.
- `tables/supplementary_tables_S1-S4.pdf` has not been rebuilt for this change.

## v3, 2026-12-14 (final literature search, December 2026)

- **Six rows checked by a second author (2026-12-16).** The entries of Surg-UniWorld, SurgDiff, KVLR, OcularWorldSim, OCT-DeformNet, and Robertshaw et al. were checked against the sources by N.O. One value changed: 1a of KVLR is `no`, because the 9-D instrument pose that conditions the model is reconstructed from clinical video by pose tracking, without robot logs, which rule 5 treats as a surrogate for the robot's action (as for SWoMo and ColonoWorld). The row moves from kinematics-conditioned prediction to pseudo-action conditioning in S2 (row 17; the rows of Cosmos-H-Surgical-Simulator, SurgCast, the blob representation, and Cosmos3-H-Dreams become 18 to 21). Twelve entries keep their values with more specific details and locations: Surg-UniWorld 4b (the control-subset figure describes one recorded future); SurgDiff 2a (the sentence of the source, not measured); KVLR 4b; OcularWorldSim 1c, 2e, 4b, 5a, 5c; OCT-DeformNet 1b (one step, offline) and 5a (a distance without a success threshold); Robertshaw et al. 5a and 5c (the reward of Eq. 1 holds no safety term). Kept against a recommendation of the check, with the reason in `tables/requirement_items.md`: 2a of SurgDiff (rule 1; six of the twelve rows with 2a `yes` rest on a statement of the authors alone) and 5a and 5c of OcularWorldSim (rule 8; computed in rollouts of the learned model, no value reported, source of the contact force not stated). Rules 5 and 8 are worded more fully; no rule is changed. Counts over the 41 rows: 1a 19 (was 20); all others unchanged (1b 13; 1c 11; 1a, 1b, and 1c together 10; 2a 12; 2e 8; 3b 25; 4b 17; 5a 10; 5c 3; 6a 2). A conference paper of the same name as OCT-DeformNet (IEEE ICRA 2026, doi:10.1109/ICRA57385.2026.11697359) is noted in `tables/requirement_items.md`; the entries are from the preprint, which does not refer to it. `requirement_items.md` also said that 3b is `yes` in 24 rows; it is 25 since the SurgDiff change.
- **SurgDiff recorded from the full text (2026-12-16).** The row had been recorded from the abstract. In the full text the "quaternion" prompt is a text of phase, instrument, verb, and target, the training data are 3,019 eight-frame clips of CholecT50 and CholecSeg8k, and the evaluation is FVD, FID, KID, and IS on CholecT50. Entries 2a (stated by the authors), 3b, and 4b become yes; the mark and the note on the abstract are removed. Counts over the 41 rows: 2a 12, 3b 25, 4b 17; the others are unchanged.
- **Search run again in every database of the earlier searches (2026-12-16).** The final search of December 2026 was repeated in arXiv, PubMed, OpenAlex, and Semantic Scholar and in the proceedings of the conferences of 2026, and IEEE Xplore and Google Scholar were used to check for omissions. The three absence statements of the article stand.
- **S2, six rows added (35 to 41).** Surg-UniWorld (arXiv 2608.06770) and SurgDiff (IEEE RCAR 2026; recorded from its abstract, the full text was not available) under pseudo-action conditioning; KVLR (arXiv 2605.08712, NeurIPS 2026), conditioned on instrument kinematics reconstructed from clinical video; OcularWorldSim (IEEE Access 14, 99426), an action-conditioned model learned from simulator commands in which a policy is optimized with no outcome reported, role (c) as intended; OCT-DeformNet (arXiv 2612.20335), a deformation model learned on a bench under optical coherence tomography and used for palpation planning, role (f), with its plans not executed; Robertshaw et al. (IROS 2026), planning in a simulator-learned model carried to a robot for endovascular navigation, outside the manipulation scope.
- **Requirement items.** 114 entries added (1,045 in all); the rows of S2 are renumbered in table order and no earlier entry is changed. Counts over the 41 rows: 1a 20; 1b 13; 1c 11 (all three in 10); 2a 11; 2b 1; 2c 0; 2d 0; 2e 8; 3a 32; 3b 24; 4a 1 and 32 from recorded frames or states; 4b 16; 4c 3; 5a 10; 5b 0; 5c 3; 6a 2; 6b 2; 6c 6. The entries of the six new rows await verification by a second author.
- **6a.** OCT-DeformNet compares its predicted surface with optical coherence tomography scans of three phantoms and two ex vivo tissues. It is learned on a bench, and its plans were not executed. No model learned from surgical recordings of manipulation holds 6a.
- **S2 notes.** Tissue response is scored or rated in eight rows (OCT-DeformNet added, the one row in which the reference is a measurement of the tissue). The navigation mark covers endovascular navigation.
- **S3 note.** Two recordings named without rows: a dVRK peg-transfer recording with six-axis force on the task board and no tissue (arXiv 2612.08337), and MiDAS (arXiv 2602.12407), which records the operator's side without the interface of the robot.
- `tables/supplementary_tables_S1-S4.pdf` has not been rebuilt for this change.

- **Item 2e renamed (2026-12-16).** "Tissue response measured" is now "Tissue response scored" (a score on a stated measure or an expert rating): the seven entries are expert ratings and image-based scores, and none is a physical measurement of tissue. No value is changed. The note of S2 uses the same words.
- **Check of the rows against the sources (same month).** KineState-SWAM was read again in full: its video is also scored under ground-truth joint trajectories (Table 1 of the paper), so 1a is `yes`; 2a (stated qualitatively), 2e (perceptual error restricted to interaction regions), 4a (recorded frames) and 4b (three clipping positions and three traction directions) are recorded with their pages. Counts over the 35 rows of S2 become 1a 16, 2a 10, 2e 7, 4a 27 (1 any state, 26 recorded frames or states), 4b 13. Surgical WAM: the *In-model loop* cell read "yes (in SurRoL)" while item 1b was `not reported`; the cell now reads no, with a note that the model acts as the policy inside its host simulator. S4: a reference to a figure that is no longer in the article was removed from the note. The note of S2 names two works that have no row and says why (a history-only forecaster built on SurgWMBench; a scene-specific fitted surface model).
- **Search.** The search was run again in December 2026 in arXiv (through alphaXiv), PubMed, and by web search, with the terms of the article, and its results were compared with the rows of S1 to S3. This is the final search; the inventory is dated December 2026.
- **S2, five rows added (30 to 35).** SurgGenesis (arXiv 2611.32054) and SAGA (arXiv 2611.37029) under pseudo-action conditioning; ColonoWorld (arXiv 2611.30372) and SlipWM (arXiv 2612.08226) as navigation rows outside the manipulation scope; SurgReact (arXiv 2611.39936), already cited in the article, as a data generator. All five are preprints.
- **Requirement items.** 95 entries added (931 in all); the rows of S2 are renumbered in table order and no earlier entry is changed. Counts over the 35 rows: 1a 15; 1b 10; 1c 9 (all three in 8); 2a 9; 2b 1; 2c 0; 2d 0; 2e 6; 3a 28; 3b 21; 4a 1 and 25 from recorded frames or states; 4b 12; 4c 3; 5a 7; 5b 0; 5c 2; 6a 1; 6b 2; 6c 5.
- **6a is no longer empty.** SlipWM scores the predicted advance of a robotic colonoscope tip against an electromagnetic tracker (OpenRC, a folder of Open-H; two colon phantoms). It is a navigation row and measures no tissue response; no row on surgical manipulation holds 6a.
- **S2 note.** Tissue response is measured in six rows (SurgReact added, by point tracking and against estimated geometry).
- **S3.** TACTUS (arXiv 2611.31956) added as an annotation set (note c). The note on measured state is limited to surgical manipulation and names the tracked colonoscope folder of Open-H.
- **Not added.** A procedural gastrointestinal-tract simulator for depth estimation (arXiv 2612.06937; no manipulation or tissue physics) and SHARP (arXiv 2612.06973; a policy method in SurRoL, not an environment) were read and left out of S1. Version 3 of the Open-H paper (arXiv 2604.21017v3) gives the same totals as before.
- **Absence statements.** The three statements of the article were checked against the results of this search and stand.
- `tables/supplementary_tables_S1-S4.pdf` has not been rebuilt for this change.

## v2, 2026-12-04 (requirement items in place of ratings)

- **Requirement items (Supplementary File S2).** The three-level ratings of R1–R6 (met, partially met, not met) are replaced by 19 items that can each be checked against a source, recorded for every row of S1 and S2 with the page of the version read (`tables/requirement_items.csv`; definitions and recording rules in `tables/requirement_items.md`). All 55 sources were downloaded and searched again for this purpose.
- **S1, S2.** The R1–R6 columns and the rating criteria are removed; the notes point to Supplementary File S2. The freed width goes to the text columns.
- **Corrections found on re-reading.** dVRL: its policies were run on the dVRK (reach and pick; suction and debris removal in a recreated scene); the sim-to-real cell said none. SurRoL: four tasks were run on the real dVRK, NeedlePick 43 of 50 with physical grasping; the cell said QD. GSViT: the source reports run time and phase recognition and no comparison of predicted frames with real video; the evaluation cell said next-frame prediction with grade OL, now --. SurgVeo: rated by surgeons, with no quantitative comparison with real video. With these, 18 rows of S2 (not 20) compare generated images with real endoscopic video on a reported measure.

## 2026-12-04, evening (schema 0.14, figures)

- **Schema 0.14.** Tier 4 prior work lists the Operating Room Black Box (Jung et al., 2020) and robot system data linked to outcomes in prostatectomy (Hung et al., 2018), as S4 does; the outcome channel names Hung et al. beside the Surgical Data Factory. The version gives the month, as the article does.
- **S4.** The note says that Supplementary File S1 gives the same lists of prior work and that the figure of the schema (Figure 4b of the article) gives a selection of them. Panel letters in references to the article's figures are lower case.
- **Figures.** Panel letters are lower case. Role map: Cosmos-H-Surgical and VIPER are marked as generators without action input. Data figure: the Cosmos bar is the raw web video before curation, the box compares Open-H with the action-paired corpora of general robotics, and the note on measured state is limited to robot instrument tips. Figure of the schema: Gates 2 and 3 sit between the world model and policy learning, and transfer between policy learning and hardware.

## 2026-12-04, afternoon (dates to months, rating columns, Tier 4 prior work)

- **Dates.** The notes of S2 and S3 give the month of reading (December 2026) in place of the day, as the article does (author decision).
- **S1, S2.** The six rating columns are wider (0.35 and 0.30 cm to 0.50 and 0.45 cm); the width comes from the two long text columns. S2: "preliminary ablation" reads "preliminary comparison", as in the article.
- **S4, Tier 4 prior work.** The Operating Room Black Box (Jung et al., Ann. Surg. 2020) and robot system data linked to outcomes in prostatectomy (Hung et al., J. Endourol. 2018) are listed beside the Surgical Data Factory; the outcome row names Hung et al. first.
- `tables/supplementary_tables_S1-S4.pdf` has not been rebuilt for this change.

## 2026-12-04 (S2 status and counting rule, S3 action channels, S4 Tier 3 conditions)

- **S2, MedSora.** The status goes from preprint to published: IEEE Trans. Multimedia 28, 11842-11854 (2026), as in the reference list.
- **S2, Shin et al.** The row gives the year (2019) like the other rows.
- **S2, counting rule.** The caption states that counts quoted in the article are over the rows of the table (30 rows): a row that groups several systems counts once, and as a preprint only if every system in it is one.
- **S3, note a.** Action channels of the surgical folders outside the single-platform clinical sets, from the feature names of the release (`scripts/audit_open_h_actions.py`, revision e29dda7, read on 4 December 2026): 68 folders on physical robots (113 h), one with hand-held instruments (0.4 h), and nine in simulation (76 h). In the 68, the action is named as a set-point in 22 folders (63 h), is a relative command in eight (7 h), is a pose or joint position of unnamed type in 26 (39 h), and is absent or a clip-level label in twelve (4 h). Every robot folder with a named action also holds the state reported by the robot; none holds an instrument pose measured independently of the robot. The hand-held folder (Semaphor, suturing on ex vivo tissue) gives the poses of two instruments, which its card describes as tracked without stating the method. The earlier statement that no surgical-manipulation folder holds a tracker-measured pose was made from feature names and is now limited to them. The realism tier of each folder was not assigned from the metadata.
- **S4, Tier 3.** A note states the events that a perfused ex vivo organ cannot reproduce and the conditions on scripted deviations within one animal (few per animal, ordered from the least to the most disruptive, recorded with the haemodynamic state). The conditions are stated from general surgical practice and have not been tested in a study.
- **Scripts.** `scripts/audit_open_h_actions.py` added. The compiled file under `scripts/__pycache__/` is removed and ignored.
- `tables/supplementary_tables_S1-S4.pdf` has not been rebuilt for this change.

## 2026-12-04 (S4 and schema 0.13: force at Tier 4)

- **Force at Tier 4.** The tier columns record what can be measured at a tier. Force at Tier 4 was marked as not obtainable because the telemetry is held by the vendor, while commanded action, which is equally held by the vendor, was marked as measurable. Force at Tier 4 is now partial: three-axis tip force on one clinical system with force-feedback instruments, held by the vendor. A contributor without access still records an explicit missing value with the reason `withheld_vendor`. The figure of the schema is updated.

## 2026-12-03 (S2 and figures: intended roles, wording)

- **S2, KineState-SWAM.** The role is marked as intended by the authors: the paper scores generated trajectories on held-out clips and executes no policy.
- **Role map.** KineState-SWAM carries the same mark; a blank cell means that no system was found.
- **Figure of the schema.** Panel titles name the channels, the settings and the loop. Tier 1 reads "reset; different actions from one state". The note "at least 2 platforms (dVRK, Raven II)" is removed: it was explained nowhere. Gate 2 reads "fixed in advance".

## 2026-12-03 (S4 and schema 0.12: force, energy, synchronization)

- **Force and contact.** Every force-torque stream states its sensor location (under the specimen, instrument tip, shaft or wrist, trocar, handle) and the point to which the wrench is reduced; streams from different locations are different quantities. Jaw grip force is added as a feature of the channel (`observation.meta.grip_force`). The per-frame peak is defined as the wrench at the sample of largest force magnitude.
- **Energy telemetry.** The channel is the generator log, which is measured at Tier 1 as on tissue; the Tier 1 mark goes from proxy to measurable, and the thermal response of a hydrogel is described under Outcome as a measurement on a proxy material. The figure of the schema (`figures/simulation_grade_data.pdf`) is updated.
- **Context.** Specimen preparation, fixation and preconditioning are added for Tier 1-2 specimens.
- **Synchronization note.** The 10 ms figure was described as the latency reported by SurgSync. It is the matching tolerance to which that online recorder was set; the measured latency was 6.36 ± 4.72 ms online and 1.35 ± 0.81 ms offline, and endoscope frames are stamped on arrival at the host (arXiv 2603.06919, HTML version).
- **Tissue state, prior work.** The phantom of Schüßler et al. is removed from this row: it has a force-displacement model and no measured deformation field.
- **Value source.** Stereo depth from the endoscope is video-inferred; time-of-flight and structured-light depth are measured.
- **File.** The `$schema` declaration is removed: the file describes the channels and has no validation keywords. Tier marks refer to the items of a channel that exist at that tier.
- `tables/supplementary_tables_S1-S4.pdf` has not been rebuilt for this change.

## 2026-12-03 (S1, rating of R5 in physics simulators)

- **Rating criteria, R5.** The highest level read "signals computed by the system", although in a physics engine it has been assigned by rule wherever the engine represents tissue. The criterion now says so: the signals are available from the system, computable from privileged state in a physics engine that represents tissue, whether or not a published task uses them.
- **S1 rows checked against the rule.** ORBIT-Surgical goes from met to partially met on R5: the paper describes deformable thread, tubes and cloth and no simulated organ or tissue (arXiv 2404.16027, HTML version). The other nine rows rated met name a soft-tissue model; the soft-body branch of SurRoL is a material-point simulation of deformable tissue (arXiv 2402.01181, abstract).
- **S1, RGB-D tetrahedralization.** The task cell adds the grasp-and-lift trials that the abstract reports (arXiv 2609.25642).
- `tables/supplementary_tables_S1-S4.pdf` has not been rebuilt for this change.

## 2026-12-03 (governance checklist, schema 0.11)

- **S5, consent model.** The dataset paper (arXiv 2604.21017) and the cards of the four clinical procedure sets of Open-H-Embodiment (`Surgical/cmr_surgical/{cholecystectomy,hysterectomy,inguinal_hernia,prostatectomy}/README.md`, revision e29dda7) were searched on 3 December 2026 for consent, ethics, IRB, institutional review, approval, anonymization, de-identification, pseudonymization, patient data, privacy, GDPR, HIPAA, and Helsinki. The cards contain none of these terms; the paper mentions review boards and privacy regulation only in general. The checklist records that no statement was found and that this does not show that consent or approval was lacking.
- **S5, outcome linkage.** "De-identified linked outcomes" becomes "linked outcomes without direct identifiers", with the note that such data are pseudonymized in the terms of GDPR while the key exists (Recital 26).
- **S5, regulatory evidence.** The 86% figure is given on the scale of the review it comes from (five levels; Lee et al., 2024), and the correspondence between Gate 1 and regulatory evidence is marked as our view.
- **S4 and schema 0.11.** "Counterfactuals" at Tier 1 becomes "different actions from one state"; the instrument-mounted logger is noted as shown in rabbits (Yee et al., 2026).
- `tables/supplementary_tables_S1-S4.pdf` has not been rebuilt for this change.

## 2026-12-03 (Gate 2 pass probabilities)

- **`scripts/gate2_power.py` (new).** Reproduces the figures in the note to Supplementary Table 6 of the article: the analytic pass probabilities of the Gate 2 rule when success rates are known exactly (nine policies for a single coefficient of 0.7; 0.13 at ten policies and 0.8 from about 21 for four tasks), and a simulation that adds the noise of a finite number of rollouts per policy (0.39 at 21 policies and 0.8 from about 34 with ten rollouts on each side; lower when success rates lie close together). Requires NumPy; the seed is fixed.

## 2026-12-03 (third mock review: source corrections)

Each change was checked against the source named.

- **S3, Open-H row and note a.** The feature names of all 165 `meta/info.json` files of the release (revision e29dda7) were scanned with the new `scripts/scan_open_h_features.py`. A six-axis force-torque channel is in three folders from two ultrasound contributions (16.7 h), not one; tracker-measured poses are in four ultrasound folders and one colonoscopy folder; joint effort is in twelve folders; three folders (1 h) are labelled as failure or recovery. None of the force or tracker folders records surgical manipulation. The force cell reads "ultrasound only".
- **S3, ImitateCholec.** Failure / recovery is partial: the paper records 5,155 recoveries staged from atypical instrument placements, not failed actions (Sci. Data article, read in full text).
- **S3 notes.** SurgPose is described as it is (joint states and forward kinematics with ultraviolet-marked keypoints in stereo video of pre-programmed motion). The ex vivo force recording of Pannek et al. is available on request (repository README), not unreleased.
- **S4 and schema 0.10.** Prior work for force: the phantom of Schüßler et al. is a force-displacement model from retraction demonstrations; da Vinci 5 senses three-axis tip force without grip force; the HumynexSurg-1 channel is hand force-torque, not yet validated.
- **S1.** The CRESSim-Neo throughput is that of a non-surgical soft-body pushing task (Section V-B of the paper).
- **S2.** Cosmos3-H-Dreams was reviewed on 120 clips of 7.2 s from 10 held-out recordings (model card).
- **Fig. 2.** KineState-SWAM added to role (e), S2-HWM to role (c) of the simulator row; the open role (f) cell reads "no manipulation model learned from surgical video found".
- **Fig. 3C.** ImitateCholec failure / recovery shown as partial.
- `tables/supplementary_tables_S1-S4.pdf` has not been rebuilt for this change.

## 2026-12-02 (wording: rubric, untested)

- **S1, S2.** "Rating rubric" and "the rubric in the notes" become "rating criteria" and "the criteria in the notes"; README likewise.
- **S5.** "costs are untested" becomes "costs have not been tested".
- `tables/supplementary_tables_S1-S4.pdf` has not been rebuilt for this change.

## 2026-12-02 (wording: uncommon terms)

Words that are rare in the full texts of medical-AI and robotics journals, or informal, are replaced.

- **S1.** "envs" becomes "environments"; "photoreal" becomes "photorealistic"; "unvalidated" becomes "not validated" (rubric and verdict), as in Fig. 1.
- **S3.** "recorded beside the commanded set-point" becomes "alongside"; likewise in the half-mark definition.
- **S5.** The convener's risk reads "Perceived bias".
- **Fig. 4C.** Panel title "a data flywheel with hardware in the loop" becomes "a hardware-in-the-loop cycle".
- `tables/supplementary_tables_S1-S4.pdf` has not been rebuilt for this change.

## 2026-12-02 (wording: "precedent")

"Precedent" is rare in the full texts of medical-AI and robotics journals (0.2–2.2% of articles, against 6–25% for "prior work" or "previous studies"), so it is replaced by more common terms.

- **Schema 0.9.** The keys `precedent` and `precedents` are renamed `prior_work`.
- **S4.** Column "Precedent / instrument" becomes "Prior work / instrument"; the note "Precedents by tier" becomes "Prior work by tier".
- **Fig. 2 (role map).** In the role (f) cell, "precedent used" becomes "prior work used"; the legend reads "the data prior work used".
- **README.** "published precedents" becomes "published work".
- `tables/supplementary_tables_S1-S4.pdf` has not been rebuilt for this change.

## 2026-12-02 (re-review S-11)

- **Schema 0.8.** `planned_revisions` is renamed `open_items` and its entries are stated as open conditions (keys not yet agreed with the Open-H maintainers, rates and tolerances untested in a Tier 1 pilot, no converter or validator). Keys with `in_guide=false` are described as added by this schema, and the rates and tolerances as set by the authors.
- **S4.** The note marks keys the guide does not define without calling them proposed, and states that the rates and tolerances have been neither tested in a Tier 1 pilot nor agreed with the guide's maintainers.
- **S5.** Retitled "Conditions for pooling simulation-grade surgical data across institutions". Column "Asked to contribute" becomes "Contribution"; "Rule assumed in the proposal" becomes "Rule assumed here"; obligations ("must", "will") are stated as conditions ("would have to"); the convener's risk reads "Perceived partiality"; the last sentence of Part C matches the article. The companion line gives the article's current title, and Tier 4 is "clinical recording".
- **README.** The article is described as assembling published precedents into a roadmap.
- `tables/supplementary_tables_S1-S4.pdf` has not been rebuilt for this change.

## 2026-12-02 (re-review S-18)

- **Fig. 4C.** The sub-labels "+ tip forward model" and "key-frame rollouts" are removed; neither is explained in the article.

## 2026-12-02 (re-review S-19, S-20)

- **S3 (datasets), measured state.** The note states the criterion (full: measured joint and tip state of the active arms recorded beside the commanded set-point; partial: recorded only in part). JIGSAWS becomes partial (patient-side tip pose and velocity, no joints or set-point); ImitateCholec becomes full (current and target values of tip pose and joint state). Fig. 3C follows.
- **S3, note a (correction).** The release metadata sum to 774 h and 123,296 episodes over 162 folders, not 752 h, 120,571 episodes and 154 folders: the earlier count missed eight folders nested one level deeper (`Surgical/jhu/imerse/wound_closure/point_labeled/...` and the SurgSync multitask and stitch-coldcut subfolders, 22.1 h together). The sum is now reproducible with `scripts/sum_open_h_metadata.py`.
- **S2.** The Cosmos-Surg-dVRK row gives the preliminary failure-episode ablation (mean bias error and mean per-task Pearson with and without failure episodes; knot tying higher without).
- **Fig. 3A.** Legend "robot action-paired" becomes "action-paired"; the article's legend notes that RDT2 hours are hand-held gripper demonstrations and that fewer than half of RoboJEPA's hours are action-paired.
- **New:** `scripts/sum_open_h_metadata.py` (standard library only).

## 2026-12-02 (published versions)

- Works cited as preprints whose published versions were confirmed on 2026-12-02 are now cited as published (MICCAI 2026, ICRA 2025, IROS 2025, IEEE T-ASE, IEEE Trans. Multimedia, Curr. Dir. Biomed. Eng.). **S2:** SAW is marked J. **Schema:** the liver-phantom authors are cited with the published spelling (Schüßler et al., 2024). **Fig. 4B:** same spelling.

## 2026-12-02 (internal consistency)

- **Schema 0.7.** The description gives the article's current title and points to Supplementary Table 4. The tier precedents are the same as in Fig. 4B and Supplementary Table 4; Cosmos-Surg-dVRK is cited by its year of publication (2026). Vendor force telemetry is no longer listed as something Tier 4 supplies: force at Tier 4 is vendor-held and is not obtainable by the recording group (`not_obtainable_at` unchanged).
- **S4 (schema and tiers).** Precedents by tier aligned with Fig. 4B and the schema; Tier 4 force cell reads "vendor-held telemetry".
- **Fig. 4.** Realized-action row labelled "tracked tip; encoders as proxy", so that the partial public-data cell (encoder state) matches Supplementary Table 4; the Tier 4 item "vendor force telemetry where exported" is removed.

## 2026-12-02 (confirmation search)

The three statements of absence were checked again in PubMed, OpenAlex, and Semantic Scholar on 2 December 2026.

- **S2 (surgical world models), new rows.** Blob representation (Mennillo et al., kinematics-conditioned generation on JIGSAWS), the bronchoscopy agents of Wu et al. (a latent video world model that chooses among candidate actions during navigation on a phantom, ex vivo lungs, and a live pig; marked as navigation, outside the manipulation scope), KineState-SWAM (world-action model on ImitateCholec clips), and S2-HWM (latent world model learned in SurRoL). SurgWMBench is named in the notes; it proposes no model.
- **S2, last row.** The open role (f) is stated for manipulation.
- **S3 (datasets), note.** Five further force recordings are cited (Lee et al., DaFoEs, Iacono et al., Pannek et al., Zhang et al.); the two on ex vivo tissue have not been released.

## 2026-12-02 (force recordings outside S3)

- **S3 (datasets), note.** The sentence on force-estimation recordings is corrected: they are outside the table because the table lists datasets used for world models or policy learning. The public recordings of Yang et al. (Zenodo 21036880; stereo video, joint state and measured tip force of a dVRK instrument on silicone and rigid interfaces) are named. The earlier note said such recordings were not public.

## 2026-12-02 (role map, planning)

- **Role map, role (f), surgical recordings.** The open cell now reads "Open: precedent used a broad corpus with failures" in place of "needs transitions beyond expert successes": the general-robotics precedent shows that such data sufficed, not that they are necessary. The key under the map is adjusted accordingly.

## 2026-12-01 (Tier 1 precedents)

- **S4, schema, data-roadmap figure.** The AMBF suturing environment is removed from the Tier 1 precedents: it is a simulation environment with a phantom replica, not an instrumented recording bench. Its row in S1 is unchanged.

## 2026-12-01 (channels and requirements)

- **S4 (schema by tier).** New column "Serves": the function (R1-R5) for which each channel is training data and the gate of verification (R6) that uses it as a held-out measurement. The assignment is ours.
- **Schema (`schema/episode_schema.json`, version 0.6).** Each channel carries `serves_function` and `used_by_gate`; the top-level key `requirements` states the convention.
- **Data-roadmap figure.** Panel A tags each channel row with the function it serves.

## 2026-12-01 (Open-H totals)

- **S3 (datasets), note a.** The totals of the Open-H-Embodiment row stay those of the dataset paper (780 h, 125,815 episodes, 119 datasets). The note adds what the public release holds at revision `e29dda7`: 752 h and 120,571 episodes summed from `meta/info.json` over 154 folders (three folders state no frame count or frame rate).

## 2026-12-01 (dataset name)

- **Open-H-Embodiment.** The label "v3" is removed from S3, S4, the schema and the data figure. It denoted the third arXiv version of the dataset paper and is not a name the dataset uses. The schema key `in_open_h_v3` is renamed `in_open_h`.

## 2026-12-01 (basis of the Open-H audit)

- **S3 (datasets), note a.** States where the action channel of the four clinical Versius datasets was read (release address, revision `e29dda7`, `meta/info.json` and `README.md` under `Surgical/cmr_surgical/`), the field names of `action` and `observation.state`, and how hours were computed. The label v3 and the totals of the row follow the third arXiv version of the dataset paper; the card of the release states 750 h and 120,000 trajectories in LeRobot format v2.1.
- **S4 (schema by tier), caption.** The contribution guide specifies LeRobot dataset v3.0 for new contributions; the audited release is stored in v2.1.

## 2026-12-01 — rubric: world--action models under R1

- **Rubric (notes of S1).** The partial level of R1 now names world--action models, which generate the action together with the future they predict. No rating changes (Surgical WAM was already rated partial).

## 2026-12-01 — role map: SurgCast; condition of role (f)

- **Figures.** `figures/role_map.*`: SurgCast added to role (a) of the surgical-recordings row as an intended role (¶), as listed in S2.
- **Figures.** `figures/role_map.*`: the condition in the open role (f) cell of the surgical-recordings row now reads "needs transitions beyond expert successes".

## 2026-12-01 — requirement ratings re-applied under a revised rubric; R2 checked against the sources

- **Rubric (notes of S1).** The six requirements are now rated as five functions (R1–R5: is the function present) and their verification (R6: has it been checked against reality). The rubric states that R1, R4, and R5 hold by construction in a physics engine for the states the engine represents, names the table columns from which each rating is read, and applies one yardstick for visual realism (R3) to rendered and generated images: a reported comparison with real endoscopic video. Transfer of a vision policy, which used to count towards R3, counts under R6. Validation against measurement, which used to be a condition of R2, counts under R6.
- **S1 (physics-based simulators).** R5 is now partial for the four simulators with no tissue in which damage could be computed (dVRL, AMBF, SurgVLA-Bench, Surgical Gym). R3 of the CRESSim row is now partial (its earlier rating rested on policy transfer). The soft-tissue column records what the sources state: CRESSim (tissue cutting, blood as a fluid), CRESSim-MPM (cutting), CRESSim-Neo (blood as a fluid, thermal coagulation); the surgical module of Isaac for Healthcare lists cutting, clipping, and diathermy with thermal diffusion. No single version has deformation, cutting, bleeding, and an energy effect together, so no row reaches a full rating on R2.
- **S2 (surgical world models).** R1 is now met for the six models in which a policy or planner acted in closed loop with a scored outcome (Cosmos-Surg-dVRK, Cosmos-H-Dreams, GAS, GASv2, VisuoSpatial Foresight, Shin et al.) and not met for Cosmos-H-Surgical, whose input is text. R4 is partial for Cosmos-Surg-dVRK and Shin et al. (episodes run from recorded frames or states) and not met for Surgical WAM (reset belongs to the host simulator). The in-model loop of Cosmos-Surg-dVRK is marked as policy evaluation.
- **S2, R2 checked against the sources (read 1 December 2026: 29 papers and one model card for the 26 rows).** In no row does the source show bleeding or an energy effect as a result of the model, so every R2 rating stays partial or not met. Tissue response is scored in five rows (SurgVista, SurgVeo, SurgTransfer, Cosmos-H-Surgical, Cosmos-Surg-dVRK); a note under the table says how.
- **S2, corrections found during that check.** SurgSora is trained on CoPESD (endoscopic submucosal dissection in vivo in pigs), not on clinical video. VISAGE reports FVD, PSNR, LPIPS, and SSIM and no downstream task. The training data of SG2VID, SAW, SWoMo, Cosmos-H-Surgical-Simulator, and Cosmos-H-Surgical are stated more exactly. The released Cosmos-H-Dreams checkpoint is initialized from Cosmos-H-Surgical-Simulator and post-trained on the suture-pad data of Cosmos-Surg-dVRK.
- `tables/supplementary_tables_S1-S4.pdf` has not been rebuilt for this change.

## 2026-11-30 — regulatory row of S5, article title

- **S5 (`governance/table_S5_governance_checklist.md`), Part C, regulatory evidence.** The FDA guidance on the credibility of computational modeling and simulation defines its subject as first-principles (physics-based or mechanistic) models and excludes statistical or data-driven models. The row now says that a physics-based simulator is judged under ASME V&V 40 and that guidance, and that for data-driven models Gate 1's measurement-based validation would be the corresponding evidence.
- **Figures.** `figures/simulation_grade_data.pdf`: the three gate boxes of panel C now state what each gate measures; the proposed pass rules are in Supplementary Table 6 of the article. `figures/role_map.*`: the footer says that the condition in a hatched cell is the review's hypothesis. `figures/data_behind_surgical_world_models.*`: the Cosmos bar is labelled as raw video before curation, and the heading of the note in panel A reads "The gap is also in channels."
- **README.** The article title is now "World models as training simulators for surgical robots".

## 2026-11-30 — schema 0.5: value source, hand-held instruments, Tier 4

- **Schema (`schema/episode_schema.json`, version 0.5).** Every feature now carries `value_source` (measured, sensor_estimated, video_inferred, simulated) and `source_method`; Gate 1 uses measured values only. New `observation.meta.embodiment` (robotic_teleoperation, robotic_autonomous, handheld_instrumented): for conventional laparoscopy recorded with an instrument-mounted logger, `action` holds the instrument pose and jaw state from the logger, which also serves as a sensor-estimated realized action (Yee et al., 2026). Force: a bench sensor is the reference and instrument or handle sensors are calibrated against it (HumynexSurg-1, Huang et al., 2026). Tissue state: video-inferred point tracks are kept as a separate inferred feature (SurgTAP-3D, Guo et al., 2026; EndoGSim, Liu et al., 2026), so Tier 4 is now a proxy tier for this channel. Tier 4 is renamed "clinical recording at scale (robotic teleoperation and instrumented laparoscopy)", with latent actions from action-free video listed as a precedent (Koju et al., 2025, 2026). OR-X removed from the Tier 2 precedents in the JSON, as it already had been in S4 on 2026-11-27.
- **S4.** The same changes in the table: hand-held action in the commanded-action row, instrument-mounted logger as a realized-action instrument, the reference/calibrated division for force, video-inferred tracks in the tissue row (Tier 4 partial), the value-source field in the provenance row, and a table note. `tables/supplementary_tables_S1-S4.pdf` rebuilt.
- **Figure.** `figures/simulation_grade_data.pdf`: Tier 4 renamed in panel B and the new precedents added.

## 2026-11-27 — corrections after checking every cited source against its full text

- **S1 (physics-based simulators).** Mussin et al.: MPM step time 1.7–5.9 ms (was 2.1–5.9). TET: landmark error is an RMSE of 11.8 mm (rigid registration 5.9 mm, static model 14.2 mm), not a median. ORBIT-Surgical needle lift is marked as a state-based policy.
- **S2 (surgical world models).** FoMo-FD follows the accepted journal version: 95.6% detection, 2.5% false alarms; status is now J. SurgVista is conditioned on instrument keypoint trajectories taken from video, not on robot kinematics; its row moved to the pseudo-action group (after SAW), with GraSP, SurgToolLoc-2022, and CholecTrack20 as data and no simulator role. VisuoSpatial Foresight: 7,115 episodes (was 7,003). SurgWM: data given as SurgToolLoc-2022; the approximate hour count was removed. Cosmos-H-Dreams: training a policy on generated episodes is listed as future work.
- **S3 (datasets).** StereoMIS: 16 sequences (3 porcine, 3 human), was 11. Note a now says the Open-H entries were checked against the dataset cards and metadata of the release.
- **S4 (schema by tier).** OR-X removed from the Tier 2 precedents (its public page does not support the claim). Caption wording made explicit for the column "In Open-H v3".
- **S5 (governance checklist).** FedSurg cited in its journal version (Medical Image Analysis 115, 104290) and described as generalizing poorly to an unseen centre. Lee et al. 2024 moved to the sentence on autonomy levels (86% of the surgical robots cleared by the FDA from 2015 to 2023 were at the lowest level).
- **Captions of S1 and S2.** The evidence grades (RC, RO, SQ, OL, QD) are defined in the captions, from strongest to weakest.
- **Figure.** `figures/simulation_grade_data.pdf`: OR-X removed from the Tier 2 precedents in panel B.
- References that were preprints and have since been accepted are cited in their accepted versions in the supplementary PDF.

## 2026-11-25 — v1.0-submission

- Tables S1–S4, the role map, the episode schema (version 0.4), and the governance checklist as submitted with the manuscript. Literature cut-off: November 2026.
- Figures 2–4 of the article added (role map and data figure shown in the README).
