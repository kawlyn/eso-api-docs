+++
title = "HasAgreedToEULA"
api_version = "101051"
category = "General"
+++

# HasAgreedToEULA

Checks whether the user has agreed to a specific End User License Agreement (EULA) type.

## Signature

```lua
HasAgreedToEULA(*[EULAType|#EULAType]* _eulaType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| eulaType | [EULAType|#EULAType] | The type of EULA to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasAgreed | bool | True if the user has agreed to the EULA, false otherwise. |

## Example

```lua
local hasAgreed = HasAgreedToEULA(EULA_TYPE_ADDON_EULA)
