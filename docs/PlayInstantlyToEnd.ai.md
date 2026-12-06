+++
title = "PlayInstantlyToEnd"
api_version = "101051"
category = "General"
+++

# PlayInstantlyToEnd

Plays a timeline to its end immediately, optionally ignoring animation callbacks.

## Signature

```lua
PlayInstantlyToEnd(bool ignoreCallbacks)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| ignoreCallbacks | bool | If true, ignores animation callbacks. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.crossfadeAnim:PlayInstantlyToEnd()
