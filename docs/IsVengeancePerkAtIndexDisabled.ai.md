+++
title = "IsVengeancePerkAtIndexDisabled"
api_version = "101051"
category = "General"
+++

# IsVengeancePerkAtIndexDisabled

Checks whether a vengeance perk at a specific index and role is disabled.

## Signature

```lua
IsVengeancePerkAtIndexDisabled(luaindex globalPerkIndex, luaindex:nilable roleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| globalPerkIndex | luaindex | The index of the vengeance perk to check. |
| roleIndex | luaindex:nilable | The index of the role to check against. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDisabled | bool | True if the perk is disabled, false otherwise. |

## Example

```lua
local isDisabled = IsVengeancePerkAtIndexDisabled(self.index, self.slot)
