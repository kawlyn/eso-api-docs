+++
title = "GetFrameDeltaSeconds"
api_version = "101051"
category = "General"
+++

# GetFrameDeltaSeconds

Returns the time elapsed since the last frame update.

## Signature

```lua
GetFrameDeltaSeconds()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| deltaSeconds | number | Time elapsed since the last frame update. |

## Example

```lua
local frameDeltaSecs = zo_min(GetFrameDeltaSeconds(), 0.25)
