+++
title = "GetFullProgress"
api_version = "101051"
category = "General"
+++

# GetFullProgress

Returns the total progress of a timeline or animation.

## Signature

```lua
GetFullProgress()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| progress | number | The total progress of a timeline or animation. |

## Example

```lua
local progress = timeline:GetFullProgress()
local durationMs = timeline:GetDuration()
local elapsedMs = durationMs * progress
