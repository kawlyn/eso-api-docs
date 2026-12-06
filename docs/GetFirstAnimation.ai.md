+++
title = "GetFirstAnimation"
api_version = "101051"
category = "General"
+++

# GetFirstAnimation

Retrieves the first animation object from a timeline.

## Signature

```lua
GetFirstAnimation()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| animation | object | The first animation object associated with the timeline. |

## Example

```lua
local animation = self.timeline:GetFirstAnimation()
