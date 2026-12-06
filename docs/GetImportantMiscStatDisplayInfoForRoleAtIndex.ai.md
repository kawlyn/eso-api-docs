+++
title = "GetImportantMiscStatDisplayInfoForRoleAtIndex"
api_version = "101051"
category = "General"
+++

# GetImportantMiscStatDisplayInfoForRoleAtIndex

Retrieves display information for a specific miscellaneous stat within a role at a given index.

## Signature

```lua
GetImportantMiscStatDisplayInfoForRoleAtIndex(luaindex roleIndex, luaindex statIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| roleIndex | luaindex | The index of the role. |
| statIndex | luaindex | The index of the stat. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| miscStat | VengeanceMiscStat | The miscellaneous stat type. |
| oldValue | number | The previous value of the stat. |
| newValue | number | The new value of the stat. |
| displayType | DerivedStatDisplayType | The type of display for the stat. |

## Example

```lua
local miscStat, oldValue, newValue, displayType = GetImportantMiscStatDisplayInfoForRoleAtIndex(self.index, statIndex)
