+++
title = "CanSkipCurrentTributeTutorialStep"
api_version = "101051"
category = "General"
+++

# CanSkipCurrentTributeTutorialStep

Checks whether the current tribute tutorial step can be skipped.

## Signature

```lua
CanSkipCurrentTributeTutorialStep()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canSkip | bool | Returns `true` if the current tribute tutorial step can be skipped, otherwise returns `false`. |

## Example

```lua
local canSkipCurrentTributeTutorialStep = CanSkipCurrentTributeTutorialStep()
if canSkipCurrentTributeTutorialStep then
    KEYBIND_STRIP:UpdateKeybindButtonGroup(self.keybindStripDescriptor)
end
