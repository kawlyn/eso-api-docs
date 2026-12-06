+++
title = "HasAcceptedLFGReadyCheck"
api_version = "101051"
category = "General"
+++

# HasAcceptedLFGReadyCheck

Checks whether the player has accepted the LFG ready check.

## Signature

```lua
HasAcceptedLFGReadyCheck()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasAcceptedReadyCheck | bool | True if the player has accepted the ready check, false otherwise. |

## Example

```lua
if inReadyCheckState and HasAcceptedLFGReadyCheck() then
