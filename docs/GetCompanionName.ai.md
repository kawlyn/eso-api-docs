+++
title = "GetCompanionName"
api_version = "101051"
category = "General"
+++

# GetCompanionName

Returns the name of the companion associated with the specified companion ID.

## Signature

```lua
GetCompanionName(integer companionId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| companionId | integer | The ID of the companion. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the companion. |

## Example

```lua
local companionId = 1
local name = GetCompanionName(companionId)
local colorizedName = COMPANION_NAME_COLOR:Colorize(name)
