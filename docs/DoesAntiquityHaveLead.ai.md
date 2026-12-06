+++
title = "DoesAntiquityHaveLead"
api_version = "101051"
category = "General"
+++

# DoesAntiquityHaveLead

Checks whether the specified antiquity currently possesses lead.

## Signature

```lua
DoesAntiquityHaveLead(*integer* _antiquityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The unique ID of the antiquity to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasLead | bool | True if the antiquity has lead, false otherwise. |

## Example

```lua
local antiquityId = 12345
local hasLead = DoesAntiquityHaveLead(antiquityId)
if hasLead then
    print("This antiquity has lead.")
end
