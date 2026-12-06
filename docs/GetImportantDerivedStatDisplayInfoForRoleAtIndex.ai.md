+++
title = "GetImportantDerivedStatDisplayInfoForRoleAtIndex"
api_version = "101051"
category = "General"
+++

# GetImportantDerivedStatDisplayInfoForRoleAtIndex

Retrieves display information for a specific derived stat within a role at a given index.

## Signature

```lua
GetImportantDerivedStatDisplayInfoForRoleAtIndex(*luaindex* _roleIndex_, *luaindex* _statIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| roleIndex | luaindex | The index of the role. |
| statIndex | luaindex | The index of the derived stat. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| derivedStat | [DerivedStats|#DerivedStats] | The derived stat type. |
| oldValue | integer | The previous value of the stat. |
| newValue | integer | The new value of the stat. |
| displayType | [DerivedStatDisplayType|#DerivedStatDisplayType] | The type of display for the stat. |

## Example

```lua
local statType, oldValue, newValue, displayType = GetImportantDerivedStatDisplayInfoForRoleAtIndex(self.index, statIndex)
