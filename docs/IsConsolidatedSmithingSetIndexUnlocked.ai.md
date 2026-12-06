+++
title = "IsConsolidatedSmithingSetIndexUnlocked"
api_version = "101051"
category = "General"
+++

# IsConsolidatedSmithingSetIndexUnlocked

Checks whether the smithing set at the specified index is unlocked.

## Signature

```lua
IsConsolidatedSmithingSetIndexUnlocked(luaindex setIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| setIndex | luaindex | The index of the smithing set to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUnlocked | bool | True if the set is unlocked, false otherwise. |

## Example

```lua
local isUnlocked = IsConsolidatedSmithingSetIndexUnlocked(1)
