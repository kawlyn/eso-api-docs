+++
title = "GetFrameDeltaTimeMilliseconds"
api_version = "101051"
category = "General"
+++

# GetFrameDeltaTimeMilliseconds

Returns the time elapsed since the last frame in milliseconds.

## Signature

```lua
GetFrameDeltaTimeMilliseconds()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| frameDeltaTimeInMilliseconds | integer | Time elapsed since the last frame in milliseconds. |

## Example

```lua
local dt = GetFrameDeltaTimeMilliseconds()
ZO_ScrollRelative(self, -scrollInput * self.magnitude * self.baseMagnitude * dt)
