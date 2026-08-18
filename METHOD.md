# TAYA-STEPS method

## Purpose

TAYA-STEPS translates stated-preference estimates into service-planning scenarios. It is not a treatment recommender and it does not estimate clinical effectiveness.

## DCE pathway attributes in the prototype

1. Time to first TAYA support contact
2. How the first contact occurs
3. Who provides access and engagement support
4. Parent/carer involvement and information sharing
5. Number of additional brief engagement contacts
6. Family out-of-pocket cost for the TAYA pathway

The clinical treatment does not vary between DCE alternatives.

## Preference prediction

Separate adolescent and parent/carer models are used. The prototype uses synthetic coefficients fitted to reproducible simulated data. For a user-defined service profile, TAYA-STEPS constructs the model vector, calculates the linear predictor, converts it to a predicted probability with the logistic function, and uses the stored covariance matrix to display a simulated 95% model interval.

## Resource translation

A planning starter rate is applied to a user-defined eligible population. By default, the tool uses the lower of predicted youth acceptance and predicted parent/carer endorsement as a conservative planning quantity. Users can instead select either prediction or enter a custom planning rate. This rate is not a family utility function and is not an estimated probability that both members of a dyad will agree.

Professional hours = planning starters x direct contact minutes / 60 x (1 + documentation and supervision uplift).

FTE = professional hours / productive hours per FTE.

Direct service cost = professional hours x professional cost per hour + planning starters x other direct cost per starter.

## Study 2 replacement

After Study 2, the synthetic model will be replaced with the registered adolescent and parent/carer models. The model version, coefficient vector, covariance matrix, coding scheme and prediction functions will be versioned together. Study 3 configuration selection will be restricted to pathways confirmed as feasible by the clinical site and will consider preference predictions, workforce and cost together.
