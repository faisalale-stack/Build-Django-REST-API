from rest_framework import serializers 
from .models import Product 
from rest_framework.reverse import reverse 
from . import validators  

class ProductSerializer(serializers.ModelSerializer):
	edit_url = serializers.SerializerMethodField(read_only=True)
	url = serializers.HyperlinkedIdentityField(
		view_name="product-detail",
		lookup_field="pk"
	)
	
	title = serializers.EmailField(validators=[validators.validate_title_no_hello,validators.unique_product_title])
	body = serializers.CharField(source='content')
	
	class Meta:
		model = Product 
		fields = [
			'edit_url',
			'url',
			'pk',
			'title',
			'body',
			'content',
			'price',
			'sale_price',
		]

	def validate_title(self,value):
		request = self.context.get("request")
		user = request.user
		qs = Product.objects.filter(user=user,title__iexact=value)
		if qs.exists():
			raise serializers.ValidationError(f"{value} is already a product name.")
		return value 


	def get_url(self,obj):
		#return f"/api/products/{obj.pk}/"
		request = self.context.get("request") #self.request

		if request is None:
			return None 

		return reverse("product-detail",kwargs={"pk": obj.pk}, request=request)

	def get_edit_url(self,obj):
		#return f"/api/products/{obj.pk}/"
		request = self.context.get("request") #self.request

		if request is None:
			return None 

		return reverse("product-edit",kwargs={"pk": obj.pk}, request=request)
		