+++
title = "ShouldShowEULA"
api_version = "101051"
category = "General"
+++

# ShouldShowEULA

Determines whether the EULA should be shown for the specified type and returns whether the URL opens in an overlay.

## Signature

```lua
ShouldShowEULA(*[EULAType|#EULAType]* _eulaType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| eulaType | [EULAType|#EULAType] | The type of EULA to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| urlOpensInOverlay | bool | True if the URL opens in an overlay, otherwise false. |

## Example

```lua
return not LEGAL_AGREEMENT_SCREEN_GAMEPAD:ShouldShowEULA()
