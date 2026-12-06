+++
title = "GetEULADetails"
api_version = "101051"
category = "General"
+++

# GetEULADetails

Retrieves the text and button labels for a specific End User License Agreement type, along with the agreement status.

## Signature

```lua
GetEULADetails(*[EULAType|#EULAType]* _eulaType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| eulaType | [EULAType|#EULAType] | The type of EULA to retrieve details for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| message | string | The EULA text. |
| agreeText | string | The text for the agree button. |
| disagreeText | string | The text for the disagree button. |
| hasAgreed | bool | Whether the user has agreed to the EULA. |
| dialogText | string | The dialog text. |
| readCheckText | string | The text for the read check box. |

## Example

```lua
local eulaText, agreeText, disagreeText = GetEULADetails(EULA_TYPE_ADDON_EULA)
