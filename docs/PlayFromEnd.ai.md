+++
title = "PlayFromEnd"
api_version = "101051"
category = "General"
+++

# PlayFromEnd

Plays a timeline from the end position, optionally starting after a specific offset in milliseconds.

## Signature

```lua
PlayFromEnd(*integer* _offsetMs_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| offsetMs | integer | The offset in milliseconds from the end position to start playing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
timeline:PlayFromEnd()
