# A three-minute presentation

**0:00–0:30 — Question.** “We investigated whether EEG patterns support subject identification and source-defined gender classification, and how performance changes across channel groups.”

**0:30–1:00 — Method.** Show the session split: 1–3 train, 4 validation, 5 test. Explain that the same participants appear across sessions. Introduce the custom temporal CNN and ShallowFBCSPNet.

**1:00–1:45 — Results.** In the results explorer, select full-brain identity, then switch model. Explain the 98.48% and 94.72% mean report values and their observed ranges over ten seeds. Change to a regional experiment. Say clearly: “These are saved experiment results transcribed from our report; this view is not running a new EEG prediction.”

**1:45–2:20 — Prediction.** If authorized weights and matching trials have been tested in advance, switch to private inference, select task/model/trial, and run. Explain that the scores are not calibrated probabilities of correctness. If files are unavailable, say: “The inference path is implemented, but trained weights and test trials are not distributed. We are showing the reproducible evidence viewer today.” Do not substitute random predictions.

**2:20–3:00 — Limits and contribution.** Point to source attribution, privacy boundaries, channel mapping audit, and reproducible notebooks. Explain that new-person generalization is future work. Invite reviewers to inspect the repository's evidence and protocol.

## شرح سريع بالعربي

ابدأ بعرض النتائج المحفوظة، واختر المهمة والمنطقة والنموذج. وضّح أن اختلاف الجلسة لا يعني اختلاف الأشخاص. إذا كانت الأوزان والعينات الخاصة جاهزة ومجرّبة، انتقل للتنبؤ واختر رقم العينة. إذا لم تكن جاهزة، قل بوضوح إن الديمو يعرض النتائج الموثقة ومسار التشغيل، ولا تدّعي أنه يتنبأ الآن.
