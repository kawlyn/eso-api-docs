+++
title = "AgreeToEULA"
api_version = "101051"
category = "General"
+++

# AgreeToEULA

Accepts the specified End User License Agreement type.

## Signature

```lua
AgreeToEULA(*[EULAType|#EULAType]* _eulaType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| eulaType | EULAType|#EULAType | The type of EULA to agree to. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
AgreeToEULA(EULA_TYPE_ADDON_EULA)
