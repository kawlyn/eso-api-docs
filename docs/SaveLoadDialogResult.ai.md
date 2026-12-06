+++
title = "SaveLoadDialogResult"
api_version = "101051"
category = "General"
+++

# SaveLoadDialogResult

Reports the result of a save or load dialog interaction, including any error that occurred and the user's answer.

## Signature

```lua
SaveLoadDialogResult(*[SaveLoadDialogError|#SaveLoadDialogError]* _errorType_, *[SaveLoadDialogAnswer|#SaveLoadDialogAnswer]* _result_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| errorType | [SaveLoadDialogError|#SaveLoadDialogError] | |
| result | [SaveLoadDialogAnswer|#SaveLoadDialogAnswer] | |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SaveLoadDialogResult(SLD_ERROR_OUT_OF_SPACE, SLD_ANSWER_YES)
