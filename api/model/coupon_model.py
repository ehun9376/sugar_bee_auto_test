from pydantic import BaseModel, ConfigDict, Field


class Coupon(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int
    code: str
    discount_type: str = Field(alias="discountType")
    discount_value: str = Field(alias="discountValue")
    campaign_name: str = Field(alias="campaignName")


class UserCoupon(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    user_coupon_id: int = Field(alias="userCouponId")
    status: str
    coupon: Coupon


class MyCouponResponse(BaseModel):
    message: str
    data: list[UserCoupon]
