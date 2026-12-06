+++
title = "GetDerivedStatValueForRoleAtIndex"
api_version = "101051"
category = "General"
+++

# GetDerivedStatValueForRoleAtIndex

Returns the value of a derived stat for a specific role index.

## Signature

```lua
GetDerivedStatValueForRoleAtIndex(*[DerivedStats|#DerivedStats]* _derivedStat_, *luaindex* _roleIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| derivedStat | DerivedStats | The derived stat type to query. |
| roleIndex | luaindex | The index of the role to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| statValue | integer | The value of the derived stat for the specified role. |

## Example

```lua
local statValue = GetDerivedStatValueForRoleAtIndex(DERIVED_STAT_POWER, 1)
