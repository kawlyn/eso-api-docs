+++
title = "HousingEditorRequestChangeState"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestChangeState

Requests a change in the state of a specific piece of furniture in the housing editor and returns the result of the request.

## Signature

```lua
HousingEditorRequestChangeState(furnitureId, objectStateIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The unique identifier of the furniture piece. |
| objectStateIndex | integer:nilable | The index of the object state to apply, or nil to reset to default. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the state change request. |

## Example

No examples found in call sites.
