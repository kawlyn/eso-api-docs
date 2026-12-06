+++
title = "GetNumAntiquityLoreEntries"
api_version = "101051"
category = "General"
+++

# GetNumAntiquityLoreEntries

Returns the number of lore entries associated with a specific antiquity.

## Signature

```lua
GetNumAntiquityLoreEntries(integer antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLoreEntries | integer | The number of lore entries. |

## Example

```lua
local numEntries = GetNumAntiquityLoreEntries(antiquityId)
