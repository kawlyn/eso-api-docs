+++
title = "GetUnitPlatformDisplayName"
api_version = "101051"
category = "General"
+++

# GetUnitPlatformDisplayName

Returns the platform display name for a given unit tag.

## Signature

```lua
GetUnitPlatformDisplayName(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag for the target. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| platformDisplayName | string | The platform display name for the unit. |

## Example

```lua
local platformDisplayName = GetUnitPlatformDisplayName("player")
