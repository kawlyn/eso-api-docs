+++
title = "GetGameTimeSeconds"
api_version = "101051"
category = "General"
+++

# GetGameTimeSeconds

Returns the current game time in seconds since a fixed point.

## Signature

```lua
GetGameTimeSeconds()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gameTimeInSeconds | number | The current game time in seconds since a fixed point. |

## Example

```lua
local currentGameTime = GetGameTimeSeconds()
local progress = zo_mod(currentGameTime, 10) / 10
