+++
title = "HousingEditorRequestChangeOrientation"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestChangeOrientation

Requests a change in the orientation of a piece of furniture in the housing editor.

## Signature

```lua
HousingEditorRequestChangeOrientation(id64 furnitureId, number pitchRadians, number yawRadians, number rollRadians)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture piece. |
| pitchRadians | number | The pitch angle in radians. |
| yawRadians | number | The yaw angle in radians. |
| rollRadians | number | The roll angle in radians. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the request. |

## Example

No examples found in call sites.
