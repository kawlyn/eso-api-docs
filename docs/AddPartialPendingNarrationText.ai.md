+++
title = "AddPartialPendingNarrationText"
api_version = "101051"
category = "General"
+++

# AddPartialPendingNarrationText

Adds a string to the pending narration queue.

## Signature

```lua
AddPartialPendingNarrationText(*string* _text_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The string of text to add to the pending narration queue. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
AddPartialPendingNarrationText("This is a partial narration string.")
