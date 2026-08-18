# TAYA-STEPS demonstration data generator
# Purpose: reproduce a synthetic matched adolescent-parent DCE and export
# demonstration coefficients. These are not empirical TAYA estimates.
#
# The coefficient directions are informed qualitatively by the evidence registry.
# Magnitudes are synthetic and must be replaced after Study 2.

set.seed(240826)

levels <- list(
  wait = c("3 days","1 week","2 weeks","4 weeks"),
  mode = c("Telephone","Secure video","Face-to-face","Choice of video or face-to-face"),
  provider = c("Trained youth / mental health support worker","Allied mental health practitioner","Provisional psychologist under supervision","Registered psychologist / mental health clinician"),
  parent = c("Young person and provider agree what is shared","Parent joins first contact and receives agreed summary","Parent joins first contact and 6-week review","Parent joins scheduled pathway contacts"),
  contacts = c("0","1","2","4"),
  cost = c("0","25","75","150")
)

wait_weeks <- c("3 days"=3/7,"1 week"=1,"2 weeks"=2,"4 weeks"=4)

# IMPORTANT: these values are DEMONSTRATION PARAMETERS, not literature estimates.
true_youth <- c(Intercept=.45, wait_weeks=-.14, cost25=-.075,
  `mode_Secure video`=.12, `mode_Face-to-face`=.22, `mode_Choice of video or face-to-face`=.30,
  `provider_Allied mental health practitioner`=.05, `provider_Provisional psychologist under supervision`=.10,
  `provider_Registered psychologist / mental health clinician`=.20,
  `parent_Parent joins first contact and receives agreed summary`=-.04,
  `parent_Parent joins first contact and 6-week review`=-.17,
  `parent_Parent joins scheduled pathway contacts`=-.38,
  contacts_1=.10, contacts_2=.18, contacts_4=.09)

true_parent <- c(Intercept=.62, wait_weeks=-.11, cost25=-.060,
  `mode_Secure video`=.06, `mode_Face-to-face`=.16, `mode_Choice of video or face-to-face`=.20,
  `provider_Allied mental health practitioner`=.11, `provider_Provisional psychologist under supervision`=.16,
  `provider_Registered psychologist / mental health clinician`=.29,
  `parent_Parent joins first contact and receives agreed summary`=.15,
  `parent_Parent joins first contact and 6-week review`=.29,
  `parent_Parent joins scheduled pathway contacts`=.22,
  contacts_1=.08, contacts_2=.17, contacts_4=.12)

# This repository already contains a fully generated JSON demonstration model.
# The production workflow should replace this simple generator with the
# registered Study 2 mixed-logit / dual-response analysis pipeline and export
# versioned model coefficients plus covariance matrices for TAYA-STEPS.
#
# Recommended production export schema:
#   model_version, respondent_group, term, estimate, standard_error,
#   covariance_matrix_id, coding, sample, estimation_date, analysis_plan_id
#
# See METHOD.md for the required production workflow.
