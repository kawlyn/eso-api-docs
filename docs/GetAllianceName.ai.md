+++
title = "GetAllianceName"
api_version = "101051"
category = "General"
+++

# GetAllianceName

Returns the localized name of the specified alliance.

## Signature

```lua
GetAllianceName(*[Alliance|#Alliance]* _alliance_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| alliance | [Alliance|#Alliance] | The alliance ID to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the specified alliance. |

## Example

```lua
local allianceName = GetAllianceName(alliance)
d(allianceName)
