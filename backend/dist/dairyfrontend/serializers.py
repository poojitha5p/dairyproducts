from rest_framework import serializers
from .models import User
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken


class SendOTPSerializer(serializers.Serializer):
    email = serializers.EmailField(required=False)
    phone = serializers.CharField(required=False)

    def validate(self, data):
        if not data.get("email") and not data.get("phone"):
            raise serializers.ValidationError("Provide email or phone")
        return data

    def create(self, validated_data):
        email = validated_data.get("email")
        phone = validated_data.get("phone")

        user, created = User.objects.get_or_create(
            email=email if email else None,
            phone=phone if phone else None
        )

        otp = user.generate_otp()

        if email:
            send_mail(
                'Your OTP',
                f'Your OTP is {otp}',
                settings.EMAIL_HOST_USER,
                [email],
            )
        else:
            print(f"OTP for {phone}: {otp}")  # Terminal print

        return user


class VerifyOTPSerializer(serializers.Serializer):
    email = serializers.EmailField(required=False)
    phone = serializers.CharField(required=False)
    otp = serializers.CharField()

    def validate(self, data):
        email = data.get("email")
        phone = data.get("phone")
        otp = data.get("otp")

        user = User.objects.filter(
            email=email if email else None,
            phone=phone if phone else None,
            otp=otp
        ).first()

        if not user:
            raise serializers.ValidationError("Invalid OTP")

        # Attach user to validated_data
        data["user"] = user
        return data

    def create(self, validated_data):
        user = validated_data["user"]

        refresh = RefreshToken.for_user(user)

        return {
            "message": "login successfull",
            "refresh": str(refresh),
            "access": str(refresh.access_token)
        }

