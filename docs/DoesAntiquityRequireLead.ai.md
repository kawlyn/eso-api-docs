+++
title = "DoesAntiquityRequireLead"
api_version = "101051"
category = "General"
+++

# DoesAntiquityRequireLead

Checks whether a specific antiquity requires a lead to be discovered or processed.

## Signature

```lua
DoesAntiquityRequireLead(*integer* _antiquityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiresLead | bool | True if the antiquity requires a lead, false otherwise. |

## Example

```lua
local requiresLead = DoesAntiquityRequireLead(antiquityFragmentId)
local meetsLeadRequirement = not requiresLead or DoesAntiquityHaveLead(antiquityFragmentId)
antiquityFragmentDiscovered = meetsLeadRequirement
