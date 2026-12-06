+++
title = "LocalizeString"
api_version = "101051"
category = "General"
+++

# LocalizeString

Returns a localized string based on a format string and up to seven arguments.

## Signature

```lua
LocalizeString(*string* _formatString_, *string* _arg1_, *string* _arg2_, *string* _arg3_, *string* _arg4_, *string* _arg5_, *string* _arg6_, *string* _arg7_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| formatString | string | The format string containing placeholders for arguments. |
| arg1 | string | The first argument to substitute into the format string. |
| arg2 | string | The second argument to substitute into the format string. |
| arg3 | string | The third argument to substitute into the format string. |
| arg4 | string | The fourth argument to substitute into the format string. |
| arg5 | string | The fifth argument to substitute into the format string. |
| arg6 | string | The sixth argument to substitute into the format string. |
| arg7 | string | The seventh argument to substitute into the format string. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| localizedString | string | The localized string with arguments substituted. |

## Example

```lua
local gameTypeString = "Capture the Flag"
local zoneNameText = LocalizeString("<<C:1>>", gameTypeString)
