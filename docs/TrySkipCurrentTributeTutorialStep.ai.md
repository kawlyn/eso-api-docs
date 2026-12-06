+++
title = "TrySkipCurrentTributeTutorialStep"
api_version = "101051"
category = "General"
+++

# TrySkipCurrentTributeTutorialStep

Attempts to skip the current tutorial step for the Tribute system.

## Signature

```lua
TrySkipCurrentTributeTutorialStep()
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
if IsTributeTutorialGame() then
    TrySkipCurrentTributeTutorialStep()
end
