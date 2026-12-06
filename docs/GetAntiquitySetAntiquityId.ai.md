+++
title = "GetAntiquitySetAntiquityId"
api_version = "101051"
category = "General"
+++

# GetAntiquitySetAntiquityId

Retrieves the ID of a specific antiquity fragment within an antiquity set.

## Signature

```lua
GetAntiquitySetAntiquityId(integer antiquitySetId, luaindex antiquityIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquitySetId | integer | The ID of the antiquity set. |
| antiquityIndex | luaindex | The index of the antiquity fragment within the set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity fragment at the specified index. |

## Example

```lua
local antiquityFragmentId = GetAntiquitySetAntiquityId(antiquitySetId, 1)
