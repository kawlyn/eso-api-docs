+++
title = "HousingEditorRequestResetEngagedTargetDummies"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestResetEngagedTargetDummies

Requests the reset of engaged target dummies and returns a result indicating the success of the request.

## Signature

```lua
HousingEditorRequestResetEngagedTargetDummies()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingRequestResult | The result of the request. |

## Example

```lua
if self.inCombat and self.inTargetDummyCombat then
    HousingEditorRequestResetEngagedTargetDummies()
end
