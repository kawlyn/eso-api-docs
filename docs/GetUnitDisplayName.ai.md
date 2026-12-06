+++
title = "GetUnitDisplayName"
api_version = "101051"
category = "General"
+++

# GetUnitDisplayName

Retrieves the display name for a specific unit.

## Signature

```lua
GetUnitDisplayName(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag identifying the unit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the unit. |

## Example

```lua
local currentGroupLeaderDisplayName = GetUnitDisplayName(GetGroupLeaderUnitTag())
