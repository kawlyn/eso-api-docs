+++
title = "GetFrameDeltaTimeSeconds"
api_version = "101051"
category = "General"
+++

# GetFrameDeltaTimeSeconds

Returns the time elapsed since the last frame update in seconds, used to calculate movement or rotation speeds.

## Signature

```lua
GetFrameDeltaTimeSeconds()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| frameDeltaTimeInSeconds | number | The time elapsed since the last frame update in seconds. |

## Example

```lua
local deltaS = GetFrameDeltaTimeSeconds()
-- Apply rotation based on delta time
node:AddRotation(deltaS * rotationSpeed)
