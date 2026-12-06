+++
title = "GetNumAntiquityLoreEntriesAcquired"
api_version = "101051"
category = "General"
+++

# GetNumAntiquityLoreEntriesAcquired

Returns the number of lore entries acquired for a specific antiquity.

## Signature

```lua
GetNumAntiquityLoreEntriesAcquired(*integer* antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLoreEntriesAcquired | integer | The number of lore entries acquired for the antiquity. |

## Example

```lua
local numLoreEntriesAcquired = GetNumAntiquityLoreEntriesAcquired(antiquityId)
