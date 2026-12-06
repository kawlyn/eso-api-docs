+++
title = "HousingEditorGetPendingBadLinkResult"
api_version = "101051"
category = "General"
+++

# HousingEditorGetPendingBadLinkResult

Returns a `HousingRequestResult` value indicating the specific reason for a pending furniture link failure in the housing editor.

## Signature

```lua
HousingEditorGetPendingBadLinkResult()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingRequestResult | A result code used to display a localized string describing the bad link issue. |

## Example

```lua
local result = HousingEditorGetPendingBadLinkResult()
