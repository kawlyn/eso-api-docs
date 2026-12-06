+++
title = "GetSkyshardHint"
api_version = "101051"
category = "General"
+++

# GetSkyshardHint

Returns the hint text associated with a specific skyshard ID for display in tooltips.

## Signature

```lua
GetSkyshardHint(*integer* _skyshardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skyshardId | integer | The ID of the skyshard. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skyshardHint | string | The hint text for the skyshard. |

## Example

```lua
local skyshardId = 12345
local hint = GetSkyshardHint(skyshardId)
print(hint)
