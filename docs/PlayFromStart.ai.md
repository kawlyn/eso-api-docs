+++
title = "PlayFromStart"
api_version = "101051"
category = "General"
+++

# PlayFromStart

Starts a timeline animation from the beginning, optionally waiting a specified number of milliseconds before starting.

## Signature

```lua
PlayFromStart(*integer* _offsetMs_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| offsetMs | integer | The time in milliseconds to wait before starting the animation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.timeline:PlayFromStart()
