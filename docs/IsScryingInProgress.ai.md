+++
title = "IsScryingInProgress"
api_version = "101051"
category = "General"
+++

# IsScryingInProgress

Checks whether the scrying activity is currently in progress.

## Signature

```lua
IsScryingInProgress()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInProgress | bool | True if scrying is in progress, otherwise false. |

## Example

```lua
if bypassHideSceneConfirmationReason == nil and IsScryingInProgress() then
    RequestScryingExit()
else
    SCRYING_SCENE:AcceptHideScene()
end
