+++
title = "GetNumberOfSlotFlagsForPerkAtIndex"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumberOfSlotFlagsForPerkAtIndex

Returns the number of slot flags associated with the perk at the specified global perk index and optional role index.

## Signature

```lua
GetNumberOfSlotFlagsForPerkAtIndex(luaindex globalPerkIndex, luaindex:nilable roleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| globalPerkIndex | luaindex | The index of the perk in the global perk list. |
| roleIndex | luaindex:nilable | The index of the role to check flags for. Can be nil. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSlotFlags | integer | The number of slot flags for the specified perk and role. |

## Example

No examples found in call sites.
