+++
title = "GetGameTimeMilliseconds"
api_version = "101051"
category = "General"
+++

# GetGameTimeMilliseconds

Returns the current game time in milliseconds since the game started.

## Signature

```lua
GetGameTimeMilliseconds()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gameTimeInMilliseconds | integer | The current game time in milliseconds. |

## Example

```lua
local currentTime = GetGameTimeMilliseconds()
local cooldownEnd = currentTime + 1000
