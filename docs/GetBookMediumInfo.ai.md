+++
title = "GetBookMediumInfo"
api_version = "101051"
category = "General"
+++

# GetBookMediumInfo

Retrieves information about a specific book medium, including background texture, page dimensions, and UI sounds.

## Signature

```lua
GetBookMediumInfo(mediumId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mediumId | integer | The ID of the book medium to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bg | textureName | The background texture name for the book. |
| numPages | integer | The number of pages in the book. |
| pageWidthPixels | integer | The width of a page in pixels. |
| pageHeightPixels | integer | The height of a page in pixels. |
| pageYOffsetPixels | integer | The vertical offset of the page in pixels. |
| leftPageXOffsetPixels | integer | The horizontal offset of the left page in pixels. |
| rightPageXOffsetPixels | integer | The horizontal offset of the right page in pixels. |
| openUISound | string | The sound played when the book opens. |
| closeUISound | string | The sound played when the book closes. |
| turnPageUISound | string | The sound played when a page is turned. |

## Example

```lua
local medium = 1
local bg, numPages, pageWidth, pageHeight, pageYOffset, leftPageXOffset, rightPageXOffset, openSound, closeSound, turnPageSound = GetBookMediumInfo(medium)
