+++
title = "SetSkipAnimationsBehindPlayheadOnInitialPlay"
api_version = "101051"
category = "General"
+++

# SetSkipAnimationsBehindPlayheadOnInitialPlay

Controls whether animations skip to the current playhead position on the first play or start from the beginning.

## Signature

```lua
SetSkipAnimationsBehindPlayheadOnInitialPlay(*bool* _skipAnimations_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skipAnimations | bool | Controls whether animations skip to the current playhead position on the first play or start from the beginning. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.persistentTimeline:SetSkipAnimationsBehindPlayheadOnInitialPlay(false)
