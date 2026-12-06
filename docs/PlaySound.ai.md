+++
title = "PlaySound"
api_version = "101051"
category = "General"
+++

# PlaySound

Plays a sound file identified by the provided string name.

## Signature

```lua
PlaySound(*string* _soundName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| soundName | string | The name of the sound to play. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
PlaySound(SOUNDS.MARKET_PREVIEW_SELECTED)
