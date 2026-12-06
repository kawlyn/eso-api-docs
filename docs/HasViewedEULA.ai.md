+++
title = "HasViewedEULA"
api_version = "101051"
category = "General"
+++

# HasViewedEULA

Checks if the player has viewed the specified End User License Agreement.

## Signature

```lua
HasViewedEULA(*[EULAType|#EULAType]* _eulaType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| eulaType | #EULAType | The type of EULA to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasViewed | bool | True if the EULA has been viewed, false otherwise. |

## Example

```lua
local hasViewed = HasViewedEULA(EULA_TYPE_ADDON_EULA)
