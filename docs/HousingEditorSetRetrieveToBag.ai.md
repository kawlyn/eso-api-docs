+++
title = "HousingEditorSetRetrieveToBag"
api_version = "101051"
category = "General"
+++

# HousingEditorSetRetrieveToBag

Sets the default bag ID for retrieving items when placing them in the housing editor.

## Signature

```lua
HousingEditorSetRetrieveToBag(bagId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID to use for retrieving items when placing them in the housing editor. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
HousingEditorSetRetrieveToBag(self.savedOptions.retrieveToBag)
