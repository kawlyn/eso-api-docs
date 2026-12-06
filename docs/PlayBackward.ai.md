+++
title = "PlayBackward"
api_version = "101051"
category = "General"
+++

# PlayBackward

Initiates the reverse playback of a timeline or animation provider.

## Signature

```lua
PlayBackward()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
-- Example usage on a timeline object
self.timeline:PlayBackward()

-- Example usage on an animation provider
ZO_TRIBUTE_PATRON_SELECTION_TILE_KEYBOARD_GLOW_ANIMATION_PROVIDER:PlayBackward(self.glow, self.patronData.animateInstantly)
